---
name: profile-lookup
description: >
  Use when the user wants details on one specific person through Pearch: open
  a profile from a search result, look someone up by LinkedIn slug or work
  email, refresh an outdated profile, or get contact details they explicitly
  asked for ("show me the full profile of the second candidate", "who is
  jane@acme.com on LinkedIn").
---

# Profile lookup with Pearch

Open or enrich a single person's professional profile with the Pearch
`get_profile` tool.

## Identify the person

Pass exactly one identifier:

- `docid`: the LinkedIn slug from a search result (`john-doe-123`).
- `uuid`: the masked profile ID from free/sample results. Unmasking costs a
  flat 25 credits; say so and get the user's go-ahead first.
- `email`: resolves the email to a LinkedIn profile (6 credits).

## Ask only for what the user needs

Each option has its own cost: `with_profile` 1, `high_freshness` 2,
`reveal_emails` 6, `reveal_phones` 6, `github_enrich` 8 credits. Request
contact details only when the user explicitly asks for them. If the profile
is already in a search result the user is looking at, show that data instead
of calling the tool again.

## Present the profile

Summarise current role, career history, skills and education, then the parts
relevant to what the user is researching. Show contact details only if they
were requested and returned. Report credits used and remaining.

## Boundaries

Use the profile for the user's research. Do not contact the person on the
user's behalf or present the profile as a hiring decision.
