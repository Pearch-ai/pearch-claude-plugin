---
name: candidate-sourcing
description: >
  Use when the user wants to find people with Pearch: candidates for a role,
  experts, advisors or collaborators, from a job description or plain-language
  criteria ("find senior Go engineers in Berlin", "source 10 candidates for this
  JD", "найди ML-инженеров с опытом в рекомендательных системах"). Also use to
  page through, reopen or continue an earlier Pearch people search.
---

# Candidate sourcing with Pearch

Turn the user's hiring need into a Pearch people search, run it with the
Pearch MCP tools, and present the matches with the evidence behind each one.
The user decides who to contact and who to hire; this skill only researches.

## 1. Pin down the search before spending credits

Restate the need in one line: role, seniority, must-have skills, location,
and anything to exclude. If one of these is ambiguous enough to change the
results (for example "Berlin" vs "remote in Germany"), ask one short question.
Otherwise state your assumption and go.

Prefer `search_requirements` over a single free-text `query` when the user
gave several criteria. Write each requirement as a short, self-contained
sentence and mark `must_have: true` only for true deal-breakers. Too many
must-haves empties the result set.

## 2. Choose the search options

- `search_type`: leave the default (`fast`) unless the user asks for higher
  quality. `pro` costs 5 credits per candidate and usually takes 1-4 minutes;
  say so before using it.
- `limit`: start with 5-10 unless the user asked for a number.
- Contact details: set `reveal_emails` / `reveal_phones` only when the user
  explicitly asks for contact information, and mention that each found
  contact costs extra credits.
- `high_freshness`, `insights` and the `filter_out_no_*` filters add credits;
  use them only when the user wants what they do.
- `free: true` returns masked sample results without spending credits. Offer
  it when the user only wants to see what Pearch can find.
- Do not set `profile_scoring`. Present the evidence and let the user judge.

If the request is large (dozens of candidates, `pro`, contact reveal), call
`get_user_info` first and tell the user the expected cost against their
balance before running the search.

## 3. Run it and wait correctly

Call `search_people`. If it returns `status` `pending` or `running` with a
`thread_id`, call `get_search_status` with that `thread_id` until the results
arrive. Never start the same search again while one is running: waiting is
free, a repeated search is charged again.

For more results from the same search, call `search_people` with the same
`thread_id` and a new `offset`/`limit`; do not change the query on a thread.
To change criteria, start a new search without `thread_id`.

To reopen an earlier search, call `list_searches`, find its `thread_id`, and
read the results with `get_search_status` (people) instead of searching again.

## 4. Present the results

Show a table: name, current title and company, location, the 2-3 strongest
pieces of evidence for the stated requirements, anything missing or unclear,
and the profile link. Report `credits_used` and `credits_remaining` from the
response.

Describe how each person matches the criteria; do not rank people as
hire/no-hire or make judgements about protected characteristics. Close with
one useful refinement (narrow or widen a criterion) and wait for the user.

## Boundaries

Pearch is for research and sourcing. Do not send messages to candidates on
the user's behalf, and do not present search results as a hiring decision.
