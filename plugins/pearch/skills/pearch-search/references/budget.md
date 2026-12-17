# Project budget and continuation

For a total budget across multiple searches/pages, keep a small credit ledger in the conversation. For one simple authorized request, normal arithmetic is sufficient. Do not claim durable persistence: the ledger lives in this conversation unless the customer asks to save it somewhere the host supports. It contains no profile details, prices, API keys or raw tool responses.

Keep these entries:

- **Cap**: the explicitly authorized project budget in credits. Never raise or reset it to fit the next search.
- **Per operation** (one search or one additional page): an operation name, the approved upper estimate reserved before submission, the returned thread ID once known, the credits charged so far and whether it is settled.
- **Per thread**: the latest verified cumulative `credits_used`.

Rules:

- Reserve the upper estimate of an already approved scope before submitting. If it does not fit in the cap minus spent and reserved credits, stop and ask; do not submit. Example numbers in a ledger illustrate the method, not Pearch prices.
- Bind the returned thread ID to the operation. If submission times out without an ID, keep the reservation and recover through search history rather than resubmitting.
- `get_search_status.credits_used` is documented as the whole thread's cumulative charge. Record only the increase over the previous verified total for that thread; repeated observations must not add the charge again. For another page on the same thread, reserve a new operation on the same thread and count only its increment. Never assume the same semantics for a different tool without verification.
- A completed operation is settled and releases what is left of its reservation. A missing charge is unknown, even on complete or error: keep the reservation and do not substitute zero.
- Summarize as spent, reserved and available credits whenever the customer asks or before the next paid action.

A decreasing or stale charge, a charge that changes after settlement, an unmatched thread or an actual charge above the approved upper estimate is a reconciliation stop, not grounds to retry spending. Report it and pause paid actions until it is resolved, even if the cap still has room. An observed budget overrun must be reported and stops further paid actions.

A pending reservation does not prove completion. Recover that operation first. Do not automatically free reserved cost on timeout, promise a refund, or reset the cap. A fresh conversation without the earlier ledger requires the previous thread IDs and confirmed/reserved spending before asserting how much budget remains.
