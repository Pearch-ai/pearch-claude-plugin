# Bounded support and escalation

First classify only as far as evidence supports: connection/auth; request mapping; pending/recovery; missing capability; search evidence/quality; contact-data expectation; account/credits; unknown. This is a decision framework, not a fixed list of historical fixes.

First locate the customer's current step: connecting, preparing a first request, waiting, reviewing, or integrating. Read only the public guide needed for that obstacle. Keep the customer's brief, choices and previous attempts in the current conversation; when the obstacle is resolved, resume that step instead of restarting onboarding.

Default reply: a short answer, one action and at most one source. Ask one focused missing-context question rather than sending a questionnaire. A general product question needs no account interrogation. Customer-specific balance, access, discounts, reimbursements, workspace transfers or promises require authoritative account evidence or the team. Do not infer them from a past ticket. If a runtime error contradicts the actual payload, preserve both and escalate; do not prescribe an irrelevant parameter change or claim the cause is proven.

Use at most one necessary clarification and two targeted read-only diagnostic checks per issue before reassessing. A docs lookup or tool inspection that tests a hypothesis counts as a check. Skip checks already supplied in the conversation. Do not perform a new paid search as a diagnostic without authorization.

Escalate now when a previous relevant recommendation failed, the user requests a human, sources conflict, a needed capability is absent, or the answer remains uncertain after those checks. Explain the uncertainty briefly, then prepare this minimal packet using known data:

Preparing an unsent draft is part of this workflow: do it in the same reply when an escalation condition is met, instead of asking whether to prepare one. Ask only for missing information that materially changes the investigation. Draft preparation is not authorization to send it; delivery remains governed by the actual configured capability and user scope.

```
Summary / customer goal:
Expected behavior:
Observed behavior and impact:
Relevant sanitized request (omit credentials and unrelated data):
Search/thread/task ID and approximate time, if known:
Relevant result examples and evidence, if supplied:
Already tried / observed outcome:
Open question for investigation:
Delivery: draft, not sent
```

Omit unavailable optional fields or mark “not provided”; do not interrogate the customer just to fill the template. Do not include full conversation history, system prompts, access tokens, internal notes, unrelated profiles or unnecessary personal data.

Keep the customer acknowledgment to one or two sentences. The full field list is a collection checklist, not a form to dump into every reply. If the host can save a draft artifact within the user's authorized workspace, save the useful packet there and link it. Otherwise show a compact unsent draft containing the goal, expected versus actual outcome, relevant ID and prior attempt when known, and the investigation question. Omit missing optional fields rather than enumerating them. Do not claim a packet has been saved or delivered when it exists only in reasoning.

Acknowledge in the user’s language that the request is prepared for support and has not been sent. For example: “Подготовлено для поддержки; не отправлено.” Translate the draft field labels too; “not sent” must remain explicit in that language. This plugin has no support delivery channel. Any future delivery channel must supply trusted customer/workspace identity, a configured route, duplicate protection and a receipt; a timeout with unknown outcome must be reconciled before resending. The same issue continues the existing handoff rather than creating another ticket. None of that delivery infrastructure is supplied by these skills.
