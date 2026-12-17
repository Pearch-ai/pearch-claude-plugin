---
name: company-leads
description: >
  Use when the user wants B2B prospecting with Pearch: find companies that fit
  a profile and the relevant people inside them ("AI startups in SF with
  50-200 employees and their CTOs", "найди финтех-компании в Лондоне и их
  heads of data"). Not for searching individual candidates by skills; use
  candidate-sourcing for that.
---

# Company and lead research with Pearch

Find companies that match the user's criteria and, optionally, the people at
those companies who match a role, using the Pearch `search_company_leads` tool.

## 1. Split the request into two queries

- `company_query`: only company criteria (industry, size, location, stage,
  technology, funding).
- `lead_query`: only who to find inside those companies (role, function,
  seniority). Leave it empty if the user wants companies only.

Do not put company criteria into `lead_query`.

## 2. Keep the cost visible

Company search costs 5 credits per company plus 2 per lead, and more for
contact details, refreshed data and outreach drafts. Start small: `limit` 5
companies and `leads_limit` 1-3 unless the user asked for more. For anything
above about 20 companies, or with contact reveal, call `get_user_info` first
and state the expected cost before running the search.

Set `reveal_emails` / `reveal_phones` only when the user explicitly asks for
contact details. Use `outreach_message_instruction` only when the user asks
for draft messages; the drafts are text for the user to review, nothing is
sent.

## 3. Run, page and reopen

Call `search_company_leads`. To see more of the same search, pass its
`thread_id` and change only `limit`, `leads_limit`, `short_response` or
`omit_fields`; other parameters are rejected on a thread. To change criteria,
start a new search. `list_searches` finds earlier searches and their
`thread_id`.

## 4. Present the results

Group by company: name, the details the results include (such as size and
location) and why it matches; under each company, the leads with title,
location and profile link. Note criteria that
could not be confirmed. Report credits used and remaining.

## Boundaries

This is research for the user. Do not contact anyone on the user's behalf.
