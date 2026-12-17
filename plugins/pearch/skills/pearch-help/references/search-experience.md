# Search experience: decisions and deliverable

These are this plugin's defaults, not the API's implicit defaults: a first sample of five candidates with explanations and upfront cost disclosure. Individual customer choices take precedence. Read live public docs and discover the connected schema; never assume API and MCP defaults agree.

For a first calibration, and whenever credits are zero or unknown, use `limit=5` unless the user explicitly requests another number, with insights enabled: `free=true`. Never send `insights=false` in free mode. Use only advertised insight fields; if free mode is unavailable, explain that limitation without spending. Do not suggest purchasing credits before offering this calibration unless the user asks. Skip a new scope-confirmation question when the customer's concrete request already authorizes that mode, size and extras. Give the essential facts in a couple of sentences; keep API JSON and parameter descriptions out of the default customer answer unless requested.

## Turn the brief into a runnable search

Reuse the job description and previous answers. Extract the intended role/outcome, real rejection criteria, preferences, exclusions, geography and scope. Do not invent seniority, years, industry or location because a template has a field for them.

Ask when an ambiguity changes who is included or what is charged: current versus past experience; either skill versus both; location versus willingness to relocate; experience in the named domain versus adjacent experience. Ask the highest-impact question first, at most one per reply. If the request is already concrete and authorized, show a short interpretation and proceed without another confirmation. Two to six must-haves is advice, not a quota. Explicit mandatory conditions stay mandatory even if they exceed six.

Separate facts normally visible in a profile from screening questions. Salary acceptance, start date and willingness to relocate are usually unknown until the candidate confirms them; do not claim search verified them. Keep those questions in the handoff to the recruiter. For conflicting mandatory criteria, resolve the conflict before spending credits. Never weaken them silently.

## Explicit proposed scope

| Choice | Proposal when unspecified | Execution rule |
| --- | --- | --- |
| First sample | 5 candidates | Set `limit=5` unless the user explicitly requests another number; do not silently cap a larger authorized request at 5. This is not a service limit. |
| Mode | Free calibration first; Fast for a straightforward paid rerun | Recommend Pro for complex linked conditions/deeper recall; explain the price/time tradeoff and use the user's chosen mode. Fast and Pro are alternatives, not mandatory consecutive searches. |
| Explanations | Recommend insights for the first relevance review | Keep insights enabled in free mode. In paid mode include their separate cost in authorized scope; a paid profiles-only search remains valid. |
| Insight fields | Keep per-criterion rationale; select additional fields only if advertised | Send only fields advertised by the current tool. Missing evidence stays unknown. |
| Contacts and refresh | reveal_emails=false, reveal_phones=false, high_freshness=false | Enable only the requested authorized extras, for the selected scope. |
| Contact-availability filters | All filter_out_no_* false | They restrict the pool and may require an entitlement and credits. Having an address is different from revealing it. |
| Low-confidence fallback | fill_with_low_confidence_results=false | Do not fill a page with weaker candidates just to reach 5. |
| Strict/custom filters | No custom filters; leave strictness unset unless needed and verified | must_have expresses requirements; strict_filters is not a substitute. Its meaning differs across older descriptions. |
| Scoring | Omit profile_scoring | Current public docs say it is a compatibility field; do not use it as a quality toggle. |
| New search pagination | offset=0, no thread_id | Continuation preserves the existing thread and criteria; do not force the first-search mode on it. |
| Wait | Respect the host's timeout; use advertised wait_seconds for MCP | A wait timeout is not cancellation or a spending cap. Poll within the bounded workflow. |

Do not send table fields a tool does not advertise. Required unsupported controls are a capability gap, not a reason to guess an alias. A free calibration supplies masked candidates and per-criterion evidence from Pearch’s rationale. Label it “Pearch’s assessment” with supported / contradicted / unknown labels; identity and profile links remain masked. Changing a mode, adding explanations or revealing selected profiles may require a new charged operation; disclose that rather than implying the first search covered it.

Do not add `omit_fields` or other evidence trimming to free or paid searches. Use full returned experiences, educations, skills and expertise alongside insights. Do not request compact free responses; richness makes the calibration verifiable. `short_response` does not guarantee size or completeness across credentials. The observed response-size difference was credential-dependent, not caused by disabling insights.

When the host saves a large result to a file, use host file-read/search tools (Read/Grep or equivalent), never shell commands such as `jq` or `python`. Locate each profile and read its evidence and insights in ranges to extract the card fields. Never paste raw JSON into the answer. If file tools are unavailable, explain the host limitation instead of silently trimming or rerunning the search.

## Cost conversation

Cost examples use only agreed or proposed scope, such as the 5-profile rerun; never introduce volumes the user did not mention.

After useful free calibration, propose rerunning the same brief as a paid search to obtain names and links; the returned people may differ. Compare the account's own per-person rates for the chosen mode plus insights with individual masked-profile unmasking, which costs more per person. Do not unmask automatically. State missing tariffs as unknown, and do not hard-code observed prices as promises.

Before the first charge, present one compact scope: number, mode, paid extras, workspace-specific estimate and its basis. Prefer a verified upper estimate when the tariff/units support it; distinguish that from an enforced maximum. If account pricing cannot be obtained through a safe response, use a current public rate only as an illustrative reference, clearly not an account quote. Unknown prices or billing units must remain unknown. Do not print raw account responses.

Do not hard-code reference prices into the plugin or infer monetary currency from credits. A hard customer cap requires a verified bound within it or server enforcement; a small limit alone is not a hard budget control. Once scope and cost basis are authorized, do not ask again for the same action. Reconfirm only a material expansion: more profiles outside the agreed scope, Pro upgrade, refresh or contacts. Afterward report actual returned credits_used, or say that actual charge was not supplied. Preserve authorized scope across status checks.

Distinguish a per-request cap from a total session/project budget. Continue accounting for already spent or reserved scope when the user gave a total budget; starting a new thread does not reset that authorization. Do not promise a refund or assume an unknown previous charge is zero.

## Candidate deliverable

Start with the useful outcome: number returned, number whose EVERY mandatory criterion is supported by the supplied evidence, and number still unconfirmed or contradicted. Count from the criterion assessments, not the API score. If a mandatory criterion or the evidence needed to assess it is unavailable, say the supported count cannot be established. Do not describe all returned profiles as matching candidates. Briefly include mode and actual charge when available; mention criteria or pagination only when they help the next decision. Do not treat total_estimate as an exact available pool or a short page as exhaustion.

In chat, use rich evidence cards, normally the first sample. Respect a requested JSON/CSV format or larger list; disclose if only a subset is displayed. Each candidate needs:

- The returned identity (or masked label), role/company and location only when present, with the name linked in this first answer using a returned public HTTP(S) profile URL. A returned LinkedIn-specific slug can form a LinkedIn profile link; an arbitrary docid cannot. If no safe public profile link is supplied, state that briefly rather than asking the customer to request links later or spending credits to obtain one. Never use javascript/data URLs, private endpoints, or URLs with credential parameters. Keep stable ID and API rank in a structured export; records can come from other sources.
- Current role and company with start date when present, plus total experience if returned. If deriving a total from dated roles, label the calculation and avoid double-counting overlapping jobs; incomplete history means the total is unknown.
- 1–2 dated, quoted facts from `experiences` supporting mandatory criteria. Use the actual returned wording and dates; when fewer facts are available, say so. Consider educations, skills and expertise too, without treating inferred skills as direct proof. Show per-criterion insights as “Pearch's assessment” beside the evidence, and expose disagreements.
- For free or paid results with `picture_url`, show the photo in the card as a Markdown image where supported, otherwise a short “photo” link. Use only the returned HTTPS URL as is; do not download, proxy, resize or alter it, or use it to search for or reconstruct a name or profile. CDN links may expire; do not troubleshoot a broken photo.
- For each important mandatory requirement: supported, contradicted, or unknown, with a returned quote/fact and provenance where available. Do not invent dates or quotes. Distinguish the API's assessment from the plugin's interpretation.
- The main gap and a next screening question. A score of 4 is not 100% certainty, a probability, or proof of every requirement. Preserve backend order; if grouping contradictions separately, retain original rank and explain the grouping.
- Contact state when relevant: not requested, not revealed, revealed, or unavailable in the response. Do not turn a missing contact field into proof no contact exists.

For time-sensitive criteria, distinguish what the profile says from verified current status. An old or undated location/job is not proof that it is still current. State the available observation date and material uncertainty; do not turn a profile match into a guarantee of availability or eligibility. A supported label without an actual returned fact is not evidence.

If all mandatory criteria are supported, describe them as supported by the supplied data, not as a verified hiring decision. If a mandatory criterion is unknown, say what would establish it; if contradicted, say which fact conflicts. Keep screening-only requirements visible even when every searchable requirement matches. For the initial shortlist, do not silently exclude unknown candidates from the answer or call them confirmed fits.

Do not dump raw JSON, internal diagnostics, secrets, or unnecessary personal/contact data into the default answer. Use the supplied rationale even when identity is masked; if rationale or facts are missing, explicitly state which requirements remain unknown. Do not reconstruct masked names or links. Show mismatches honestly even when the backend assigned a high score.

Illustrative card using sample data, not a real result:

> Candidate 1 (masked), Berlin. Backend engineer at Example Systems since March 2023; total experience: 7 years (returned).
> Experience, March 2023–present: “Built Rust services for payment processing.” Experience, June 2020–February 2023: “Maintained backend APIs.”
> Pearch's assessment: Rust backend — supported by the first quote; Berlin — supported by the returned current location, not independently verified. Overall: both mandatory criteria supported by supplied data.
> Main gap: availability is unknown; confirm it during screening.

Add the photo when an HTTPS `picture_url` is returned; this sample has none. Missing evidence must remain visible even when it makes a card less impressive.

For product integration, define a customer-facing view model, not a new Pearch wire schema: stable candidate ID, API rank, returned display fields, per-requirement assessment/evidence, unknowns and contact state. Keep thread/response IDs, criteria version, pagination and cost metadata at search level. Preserve raw contract parsing separately; never send presentation fields back to Pearch as search arguments.

## Help beyond the initial result

Offer the one action that advances the user's goal, not a menu of every feature:

- Compare and shortlist returned candidates against the same brief; record explicit inclusion/exclusion reasons. Save a file only if the host supports it and the user requested persistence; otherwise state it is conversation-local.
- Refine one agreed criterion based on actual misses, preserving the others. Changed criteria mean a new search and potentially another charge.
- Load more using the same thread only when has_more_results permits it; deduplicate stable IDs and retain the approved cost scope.
- Refresh or reveal selected profiles only when requested and a supported tool can target them. Do not silently rerun the entire list to enrich one candidate.
- Export the reviewed shortlist to a local supported format; sending to an ATS, CRM or another person is a separate authorized action and requires a connector.
- Capture explicit relevance feedback. Submit it only through an advertised tool or documented authenticated API within scope; do not claim the current search MCP has a feedback tool. Otherwise keep a clearly unsent local record. Clicking a profile alone is not positive feedback.
- Explain a missing match or prepare one sanitized support packet after a bounded diagnostic attempt. Do not repeatedly spend credits trying random filters.

## Criteria, billing and evidence exceptions

Before interpreting results, compare the returned applied criteria with the customer's authorized brief, including time scope and must-have flags. The server may normalize wording; equivalent wording is fine. An added condition, changed meaning, or silently promoted requirement is not customer intent. State the material difference, mark this sample as needing investigation, and assess any shown evidence only against the original brief. Do not silently adopt the extra condition, retry a paid search, or claim the search honored the brief. Use the bounded support handoff for unresolved differences; a stricter-looking filter flag does not prove exact semantics.

Reconcile costs using the documented thread total and available account evidence. If a breakdown or per-row charge contradicts the total, show the observed total and discrepancy; do not call the search free, invent a breakdown/refund, or add contradictory fields together. A balance delta is corroborating evidence, not proof of exclusive attribution on a shared account. Keep further spending paused until the discrepancy is resolved.

For either unresolved criteria drift or conflicting billing evidence, include the actual compact support draft in this reply: customer goal, expected versus observed behavior, known thread ID, and the investigation question. In the user’s language, explicitly say that it is prepared for support and has not been sent. Do not stop at offering to prepare it or asking whether to prepare it. Follow [support workflow](support.md) for its data boundaries and delivery status.

Before calling a candidate a match, check every mandatory criterion against an actual fact. Use three assessment labels: supported by a direct fact, contradicted by an explicit conflicting fact, or unknown. An inference belongs under unknown, with the inference explained separately. Broad work descriptions do not establish a particular specialization; one unrelated listed employer or technology does not disprove other experience. An API rationale may overstate its own evidence; expose that discrepancy instead of copying its conclusion. A dated former location cannot contradict or confirm a current-location requirement: current location stays unknown. Apply the same time alignment to employment and availability. Present the sample in backend order by default. Grouping requires an explanation and original ranks.

Derive the headline from the criterion assessments: show how many profiles were returned and how many have evidence for EVERY mandatory criterion. Any unknown means the overall match remains unconfirmed; an explicit contradiction means that criterion fails. Include source links in the first answer using the contract's link rules. Before sending, reconcile the headline counts, each row's evidence and one useful next step. Missing evidence calls for calibration or screening; a more expensive mode does not by itself verify an absent fact.

Preserve relationships as carefully as keywords: delivering a project for a company does not prove employment at that company, and the client's city does not prove where the candidate worked or lived. Label the relationship actually evidenced. Include returned source links on candidate names so the user can inspect them.

When recovering a search from terse history, do not reconstruct missing must-have flags or add current residence, current employment, or direct-employment requirements. Recover results first, distinguish known criteria from ambiguous ones, and clarify the ambiguity before making an overall pass/fail judgment or changing the search. In particular, experience in a city and current residence there are different criteria.

