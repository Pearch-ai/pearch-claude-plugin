"""Local credit ledger. Pure JSON stdin/stdout; no network, file writes or billing enforcement."""
import copy
import json
import math
import sys


def amount(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        raise ValueError('Credits must be a finite nonnegative number')
    return value


def identifier(value):
    if not isinstance(value, str) or not value.strip() or len(value) > 256:
        raise ValueError('A nonempty identifier of at most 256 characters is required')
    return value


def validate(state):
    if not isinstance(state, dict) or set(state) != {'version', 'cap', 'threads', 'operations'} or type(state['version']) is not int or state['version'] != 1:
        raise ValueError('Invalid ledger; preserve the original and reconcile')
    amount(state['cap'])
    if not isinstance(state['threads'], dict) or not isinstance(state['operations'], dict):
        raise ValueError('Invalid ledger collections')
    charged_by_thread = {}
    active = set()
    for key, t in state['threads'].items():
        identifier(key)
        if not isinstance(t, dict) or set(t) != {'credits_used'}:
            raise ValueError('Invalid thread metadata')
        amount(t['credits_used'])
        charged_by_thread[key] = 0
    for key, o in state['operations'].items():
        identifier(key)
        if not isinstance(o, dict) or set(o) != {'remaining', 'upper_credits', 'charged', 'thread_id', 'settled'}:
            raise ValueError('Invalid operation metadata')
        for field in ('remaining', 'upper_credits', 'charged'): amount(o[field])
        if type(o['settled']) is not bool or o['remaining'] > o['upper_credits']:
            raise ValueError('Invalid reservation')
        expected = 0 if o['settled'] else max(0, o['upper_credits'] - o['charged'])
        if abs(o['remaining'] - expected) > 1e-9:
            raise ValueError('Reservation does not reconcile')
        thread = o['thread_id']
        if thread is None:
            if o['charged'] or o['settled']: raise ValueError('Unbound operation has a charge or settlement')
        else:
            identifier(thread)
            if thread not in charged_by_thread: raise ValueError('Missing thread ledger')
            charged_by_thread[thread] += o['charged']
            if not o['settled']:
                if thread in active: raise ValueError('Concurrent operations on one thread')
                active.add(thread)
    for key, total in charged_by_thread.items():
        amount(total)
        if abs(total - state['threads'][key]['credits_used']) > 1e-9:
            raise ValueError('Thread charge does not reconcile with operations')


def summary(state):
    spent = sum(t['credits_used'] for t in state['threads'].values())
    reserved = sum(o['remaining'] for o in state['operations'].values())
    available = state['cap'] - spent - reserved
    return {'spent': spent, 'reserved': reserved, 'available': max(0, available),
            'over_budget': available < -1e-9,
            'estimate_exceeded': any(o['charged'] > o['upper_credits'] + 1e-9 for o in state['operations'].values()),
            'unresolved_operations': [k for k, v in state['operations'].items() if not v['settled']]}


def apply(state, event):
    """Return a new state. Only normalized, secret-free metadata belongs here.

    The caller verifies tariff, scope authorization and response cost semantics.
    Never feed raw account/profile objects or credentials into this helper.
    """
    action = event['action']
    if action == 'init':
        if state is not None:
            raise ValueError('Cannot reset an existing project budget')
        state = {'version': 1, 'cap': amount(event['cap']), 'threads': {}, 'operations': {}}
    else:
        validate(state)
        state = copy.deepcopy(state)
        if action == 'reserve':
            key = identifier(event['operation_id'])
            estimate = amount(event['upper_credits'])
            if key in state['operations']:
                raise ValueError('Operation already reserved; recover it instead of submitting again')
            if estimate > summary(state)['available'] + 1e-9 or summary(state)['over_budget'] or summary(state)['estimate_exceeded']:
                raise ValueError('Budget unavailable or estimate exceeded; reconcile before spending')
            state['operations'][key] = {'remaining': estimate, 'upper_credits': estimate,
                                        'charged': 0, 'thread_id': None, 'settled': False}
        elif action == 'submitted':
            op = state['operations'][event['operation_id']]
            thread = identifier(event['thread_id'])
            if op['settled'] or op['thread_id'] not in (None, thread):
                raise ValueError('Operation cannot be rebound')
            if any(o is not op and o['thread_id'] == thread and not o['settled'] for o in state['operations'].values()):
                raise ValueError('Resolve the active operation on this thread before continuing')
            op['thread_id'] = thread
            state['threads'].setdefault(thread, {'credits_used': 0})
        elif action == 'observe':
            op = state['operations'][event['operation_id']]
            thread = op['thread_id']
            if thread is None or thread != event['thread_id']:
                raise ValueError('Response thread does not match submitted operation')
            status = event['status']
            if status not in ('pending', 'complete', 'error', 'unknown'):
                raise ValueError('Normalize the response status first')
            # Missing charge is unknown, including a failed or completed request.
            if event.get('credits_used') is not None:
                if event.get('cost_semantics') != 'thread_cumulative':
                    raise ValueError('Only verified thread-cumulative credits are accepted')
                total = amount(event['credits_used'])
                previous = state['threads'][thread]['credits_used']
                if total < previous:
                    raise ValueError('Stale or decreasing charge: reconcile before more spending')
                delta = total - previous
                if op['settled'] and delta:
                    raise ValueError('Charge changed after settlement: reconcile the operation')
                state['threads'][thread]['credits_used'] = total
                op['charged'] += delta
                op['remaining'] = max(0, op['remaining'] - delta)
                if status == 'complete':
                    op['remaining'], op['settled'] = 0, True
        elif action != 'status':
            raise ValueError('Unknown action')
    validate(state)
    return {'state': state, 'summary': summary(state)}


def main():
    try:
        request = json.load(sys.stdin)
        result = apply(request.get('state'), request['event'])
        print(json.dumps(result, ensure_ascii=False, allow_nan=False))
    except (ValueError, KeyError, TypeError) as error:
        # Do not echo user data or raw errors into an exported handoff.
        print(json.dumps({'error': str(error) if isinstance(error, ValueError) else 'Invalid ledger or event fields'}), file=sys.stderr)
        raise SystemExit(2)


if __name__ == '__main__':
    main()
