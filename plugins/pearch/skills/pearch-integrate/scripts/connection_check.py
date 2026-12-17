"""Free Pearch backend credential check. Standard library only; never print raw responses.

Without --check-connection, inspect only whether PEARCH_API_KEY is configured.
With it, make exactly one GET to the fixed official account endpoint; no retries,
redirects, searches, key creation or writes. Read the key only from the environment.
"""
import argparse
import http.client
import json
import math
import os
import re
import sys
import urllib.error
import urllib.request

ENDPOINT = 'https://api.pearch.ai/v1/user'
MAX_BYTES = 262144


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def result(status, **values):
    return {'status': status, **values}


def check(key, expected_workspace=None):
    if not isinstance(key, str) or not re.fullmatch(r'[A-Za-z0-9._~+/=-]{1,4096}', key):
        return result('credential_invalid', next_step='Configure PEARCH_API_KEY in the backend secret environment; never paste it in chat.'), 2
    req = urllib.request.Request(ENDPOINT, headers={'Authorization': 'Bearer ' + key, 'Accept': 'application/json'}, method='GET')
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=12) as response:
            if response.getcode() != 200:
                return result('unexpected_status', next_step='Ask support to verify account access.'), 3
            raw = response.read(MAX_BYTES + 1)
            if len(raw) > MAX_BYTES:
                return result('response_unverified', next_step='Account response exceeded the safe size limit.'), 3
            data = json.loads(raw)
    except urllib.error.HTTPError as error:
        code = error.code
        error.close()
        status = {401: 'authentication_failed', 403: 'access_denied', 429: 'rate_limited'}.get(code, 'upstream_error')
        if 300 <= code < 400:
            status = 'redirect_blocked'
        return result(status, http_status=code, next_step='Check the connection in the trusted platform or contact support. No automatic retry was made.'), 3
    except (ValueError, UnicodeError, RecursionError):
        return result('response_unverified', next_step='Ask support to inspect the account response. Raw data was not displayed.'), 3
    except (OSError, urllib.error.URLError, TimeoutError, http.client.HTTPException):
        return result('connection_unverified', next_step='Check network access and retry this free account check when ready.'), 3
    user = data.get('user') if isinstance(data, dict) else None
    email = user.get('email') if isinstance(user, dict) else None
    # Project only explicitly approved, typed fields; unknown payload is never returned.
    if not isinstance(email, str) or len(email) > 320 or not re.fullmatch(r'[^\s@<>="\x00-\x1f]+@[^\s@<>="\x00-\x1f]+\.[^\s@<>="\x00-\x1f]+', email) or key in email:
        return result('response_unverified', next_step='Account identity could not be safely established.'), 3
    safe = result('connected', account_email=email, key_displayed=False, search_started=False)
    workspace = data.get('organization_id')
    if isinstance(workspace, str) and re.fullmatch(r'[A-Za-z0-9_-]{1,128}', workspace) and key not in workspace:
        safe['workspace_id'] = workspace
    credits = data.get('credits_remaining')
    if ((type(credits) is int and 0 <= credits <= 10**18) or
            (type(credits) is float and math.isfinite(credits) and 0 <= credits <= 10**18)):
        safe['credits_remaining'] = credits
    if expected_workspace is not None:
        if 'workspace_id' not in safe:
            safe.update(status='workspace_unverified', next_step='Confirm workspace identity with the account owner before a paid request.')
            return safe, 4
        if safe['workspace_id'] != expected_workspace:
            safe.update(status='workspace_mismatch', next_step='Configure the credential for the intended workspace before a paid request.')
            return safe, 4
    safe['next_step'] = 'Confirm this is the intended account/workspace, then agree on the first search scope and cost.'
    return safe, 0


class SafeParser(argparse.ArgumentParser):
    def error(self, message):
        # argparse's default message can echo a credential mistakenly passed in argv.
        self.print_usage(sys.stderr)
        self.exit(2, 'Invalid options. Use --help. Credentials are accepted only through PEARCH_API_KEY.\n')


def main(argv=None, environ=None):
    parser = SafeParser(description=__doc__)
    parser.add_argument('--check-connection', action='store_true', help='Make one free account request to Pearch; never print raw account data.')
    parser.add_argument('--expected-workspace', help='Optional nonsecret workspace ID to compare after authentication.')
    args = parser.parse_args(argv)
    key = (os.environ if environ is None else environ).get('PEARCH_API_KEY')
    if not key:
        output, code = result('credential_missing', next_step='Store PEARCH_API_KEY in the backend secret environment, then rerun. Do not paste it in chat.'), 2
    elif not args.check_connection:
        output, code = result('configured_not_verified', next_step='Run again with --check-connection to make one free account request.'), 0
    else:
        output, code = check(key, args.expected_workspace)
    print(json.dumps(output, ensure_ascii=False, allow_nan=False))
    return code


if __name__ == '__main__':
    raise SystemExit(main())
