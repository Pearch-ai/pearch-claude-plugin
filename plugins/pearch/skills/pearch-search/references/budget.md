# Project budget and continuation

For a total budget across multiple searches/pages, use the bundled `scripts/budget.py` when the host offers Python execution. This helper performs local arithmetic, never calls Pearch, never writes a file, and cannot enforce server billing. For one simple authorized request, normal arithmetic is sufficient. In chat-only hosts preserve the same ledger in conversation; do not claim durable persistence.

Run `python3 <path-to-this-skill>/scripts/budget.py` with one JSON object on stdin. Each invocation takes `{"state": <previous state or null>, "event": {...}}` and returns `state` and `summary`. Pass the returned state to the next invocation. Do not reset state when starting a different thread. Store it only when the customer requests persistence. It contains no profile details, prices, API keys or raw tool responses.

Events:

- `{"action":"init","cap":20}` starts an explicitly authorized project budget in credits.
- `{"action":"reserve","operation_id":"sample-1","upper_credits":10}` reserves an already approved scope using a verified upper estimate, before submission. These numbers illustrate the interface, not Pearch prices. The helper does not verify authorization or the estimate's validity.
- `{"action":"submitted","operation_id":"sample-1","thread_id":"returned-id"}` binds a returned search ID. Preserve the reservation if submission times out without an ID; recover through search history rather than resubmitting.
- `{"action":"observe","operation_id":"sample-1","thread_id":"returned-id","status":"complete","credits_used":8,"cost_semantics":"thread_cumulative"}` records a verified cumulative charge. Normalize the real status to `pending`, `complete`, `error` or `unknown`. Missing charge: omit `credits_used`; the reservation remains unresolved even on complete/error. Do not substitute zero.
- `{"action":"status"}` summarizes spent, reserved and available credits.

`get_search_status.credits_used` is documented as the whole thread's cumulative charge. Repeated observations must not add that charge again. For another page on the same thread, reserve a new operation, bind the same thread and observe its new cumulative total; only the increment counts. Never assume the same semantics for a different tool without verification. A decreasing/stale charge, changed settled charge, unmatched thread or invalid input is a reconciliation stop, not grounds to retry spending. An observed budget overrun must be reported and stops further paid actions.

The ledger retains unresolved operations on errors. A pending reservation reaching zero does not prove completion. Recover that operation first. If `estimate_exceeded` is true, actual charges exceeded the approved upper estimate; report this and reconcile before more spending, even if the project cap has room. Restored state is checked for malformed numbers and inconsistent reservations; this validation is not tamper-proof storage. Do not automatically free reserved cost on timeout, promise a refund, or reset the cap to fit the next search. A fresh conversation without saved state requires the previous thread IDs and confirmed/reserved spending before asserting how much budget remains.
