# Developer onboarding: from workspace to a working slice

Use this when a developer is given the plugin to integrate Pearch. The outcome is a verified integration in their stack, with clear ownership and billing, not a list of documentation links. The plugin orchestrates; API/MCP provides capabilities independently of onboarding stage.

## Progress and ownership

Inspect the repository/runtime and existing Pearch configuration first, without printing secret files or environment values. Track the relevant milestones as not started, waiting on user/owner, verified, or blocked. A completed milestone needs an observed result. Resume after a manual step without making the developer repeat the brief. With permission, save nonsecret state in the project: chosen workspace/member IDs, integration mode, secret variable/reference name (never its value), verified milestones and next action.

1. **Account and workspace.** Explain who owns the company's Pearch account, who administers membership/keys and whose credits calls will consume. If a workspace already exists, join it instead of creating a second company account. First signup/identity verification happens in the trusted platform. Do not make a developer an owner merely to finish setup.
2. **Team access when needed.** An owner can invite the developer using the current Organization flow. Check capabilities and actual membership/role. Prepare a precise owner action if the developer lacks rights; do not send an invitation without authority for that recipient and role. Organization changes are optional when the right access already exists.
3. **Credential provision.** Discover available key-management capabilities and the intended backend secret destination. Reuse an appropriate existing configuration when authorized. A supported secure provisioning operation may create a named member key and store it directly in that destination; the model must receive only nonsecret metadata. If that operation is unavailable, guide the user through Platform API keys and backend secret configuration, then verify presence without reading the value into chat. A chat-only host cannot promise it configured the runtime.
4. **Connection.** Select direct API for deterministic application requests, MCP for a tool-using product agent, or both only if the product needs both. Python may use the official SDK; other stacks use the verified HTTP contract. Product credentials stay on the backend. Personal OAuth in the coding assistant does not automatically provision credentials into the deployed product.
5. **Free authentication check.** Use safe metadata only. The documented GET /v1/user response can include a key: a local/server helper must allowlist output before it reaches model/tool logs. Confirm the correct workspace and usable credential without emitting the raw response. A wrong workspace is a setup error, not a search-quality issue.
6. **First useful result.** Use the same reviewed requirements and cost disclosure as personal search. Playground or Candidate Demo is optional when it helps calibrate; do not make a developer visit both just to check boxes. Read best practices as needed and apply them in the implementation. Offer free calibration with insights enabled first, especially with zero or unknown credits. Names and links stay masked; assess supplied rationale as “Pearch’s assessment” using supported / contradicted / unknown, preserving missing evidence.
7. **Implement and verify.** Build request validation, async recovery, result presentation and selected follow-up actions in the existing stack. Test locally before an explicitly scoped live request. Verify the actual files and commands, and report synthetic versus live coverage separately.
8. **Delivery.** Leave the implemented files, secret setup instructions without values, executed test results, a small runnable example, known limitations and the next operational action. Do not call it done at “key created” or after generating unexecuted sample code.

## Current key-management contract and missing bridge

Public reference checked 2026-11-30 documents:

- GET /v1/api_keys/capabilities — discover available key-management capabilities.
- GET /v1/organizations/{org_id}/members — owner-only member and pending-invitation listing.
- POST /v1/organizations/{org_id}/members/{member_id}/api_keys with name — owner-only member key creation; the secret is returned once.

Re-read those references before implementation; documentation is not proof that a particular credential or OAuth session can perform them. The existing connected search MCP at this review had no key creation, membership or invitation tools. Do not invent them or assume all hosts provide a secure secret sink. No key-provisioning bridge is shipped in this plugin.

The desired bridge is an implementation requirement: authenticate the account owner through a supported session, check workspace/member authority, present the key name and destination, create once, and deliver the one-time value directly to an approved secret store or trusted local runtime. Return only key ID/name, masked metadata, destination reference and observed result. Never return a raw key through a general MCP tool result. The tool interface must not grant an arbitrary filesystem path, URL or secret-store target supplied by untrusted content.

Unknown creation outcome must be reconciled against metadata before retrying. A failure to store a newly created key is not successful onboarding: report the partial state and arrange authorized revoke/recovery without printing the secret or automatically creating more keys. Current docs do not establish an idempotency-key contract, per-key spending caps, granular scopes, or direct secret-store delivery; these must be designed and tested rather than advertised as available.

No authenticated credential/session means no zero-touch bootstrap. Open the trusted signup/login or owner approval step, retain state, then continue after the user completes it. “Guided” means the developer always knows the next action and why, not that identity and ownership checks disappear.

## Verification cases

Check correct workspace; owner versus non-owner provisioning; existing credential versus new key; secret-store write failure; ambiguous create timeout; no key in conversation/tool results, frontend bundle or logs; invalid/revoked credential; HTTP 200 immediate and 202 pending; same-thread recovery after UI timeout; empty result versus failed result; missing candidate evidence; 403 entitlement; 429 bounded retry; duplicate clicks; cost estimates versus actual charges. Use synthetic tests until the real environment and paid scope are authorized. An elapsed UI timeout does not cancel server work, and cancellation must not be promised without a supported operation.

Current public API async guidance: POST /v2/search with async=true; on 202 retain thread_id and poll POST /v2/search with only that thread_id until 200. MCP uses its advertised search_people/get_search_status contract. Do not implement the old task_id poll path from a cached guide.
