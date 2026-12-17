# Guide the customer through a useful outcome

Use this when onboarding or resuming an interrupted onboarding. Adapt to what the customer already knows; this is a conversation, not a fixed questionnaire.

## Give a sense of direction

At the start, briefly name the intended outcome and the few milestones that matter for this person's path. Personal use normally means connecting their assistant, agreeing a small search, and understanding its results. Product use normally means choosing API or agent MCP, wiring one backend slice, and verifying its visible behavior. Skip completed milestones. Connection alone is not the finish.

At a transition make the next action understandable: what we are doing, why it matters to the customer's goal, and what visible evidence will show it worked. Weave this into a couple of natural sentences; do not print four headings on every reply. Explain a new term once, in plain language, when it becomes relevant. Ask only the next question that materially changes the action. Do not manufacture a question when the next action is already authorized and executable.

Use the conversation to remember goal, path/host, requirements, cost choices, current milestone, returned IDs and unresolved questions. Never pretend this state is persisted between sessions. If the host has no durable state, offer a short resume note with the relevant ID only when the user pauses or needs to switch context.

## Personal path

- If tools are missing, guide the selected host's [OAuth or API-key connection](connection.md) using its current official instructions. Recruiters can use keys too; do not require OAuth for a working key-based connection. Explain that connection lets the assistant operate Pearch on the customer's behalf. Retain any recruiting brief already given; after connection continue it, not the welcome menu. Do not claim success until the tools are actually available. Server safety and authorization requirements still apply.
- Turn the person's goal into observable requirements. Explain mandatory versus preferred only if helpful: an accepted result must meet a mandatory requirement; a preference helps order results. Keep conditions that must hold together in the same requirement. Show a small proposed search with clear extras/cost scope; when approved, execute without a second ritual confirmation.
- During a wait, say the request was accepted and preserve its identifier. Continue using that identifier within the polling budget. Explain that starting again could duplicate work; do not imply a waiting request has failed.
- After results, briefly connect the observed evidence to the original goal. Identify a material gap or contradiction without making unsupported claims. Free calibration keeps names and links masked but supports criterion review from returned rationale, labeled “Pearch’s assessment” with supported / contradicted / unknown. Offer free calibration with insights enabled first, especially with zero or unknown credits; paid follow-up needs account pricing and authorized scope. Offer one relevant next action; do not overwhelm the user with every feature.

## Product path

- Learn or inspect the existing stack. Explain the API-versus-MCP choice in terms of who controls the work: backend code can call the API directly; an agent can choose the available MCP tools. Both use backend credentials for product integration. Do not require each end user to open a Pearch account.
- Start with one usable vertical slice, not a whole architecture lecture. The customer should see a submitted request, an honest pending state, and either an explained result or an actionable error. Store the relevant identifiers and recover existing work before resubmitting. Keep credentials out of browser code, chat and logs.
- When workspace access is absent, deliver the next concrete implementation step and label examples as unexecuted. When access exists, make authorized edits and run the relevant checks. A sample code block is not a working integration. Report which milestone is complete and the next unresolved one.

## Support is a detour, not a restart

Answer the immediate obstacle first using current evidence. Relate it to the interrupted step when useful. Once it is resolved, resume with the existing choices intact. If a previous relevant suggestion failed, evidence conflicts or the user asks for a human, stop troubleshooting and prepare the compact handoff. Do not call the customer problem solved merely because a draft exists. Support delivery is not connected in this plugin.

## Close with evidence

Name what the customer can now do, what was actually verified and one remaining limitation if material. For personal search, distinguish retrieved results from confirmed useful matches. For product integration, distinguish implemented/tested behavior from suggested steps. If blocked, give the exact next action and keep the original goal available for resumption. Avoid a generic tour, an invented success percentage, or a “completed” badge unsupported by evidence.
