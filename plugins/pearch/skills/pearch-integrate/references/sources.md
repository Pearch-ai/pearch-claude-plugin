# Public source map

Search, pricing, coding-agent, async and key-management references rechecked 2026-11-30; other navigation entries retained from 2026-11-22. These are navigation links, not an embedded product manual. Read the relevant page at the time of use. Without current access, disclose that verification is unavailable. Do not infer a fixed freshness guarantee from this review date.

Base: https://apidocs.pearch.ai/docs/

| Need | Current public entry point |
| --- | --- |
| Start / choose personal or product | https://apidocs.pearch.ai/docs/getting-started |
| Assistant connection and clients | https://apidocs.pearch.ai/docs/personal-agent |
| Product API or agent choice | https://apidocs.pearch.ai/docs/product-integration |
| Direct API credentials and first call | https://apidocs.pearch.ai/docs/api-setup |
| Agent MCP integration | https://apidocs.pearch.ai/docs/product-agent-mcp |
| Full coding-agent setup | https://apidocs.pearch.ai/docs/llm-instructions |
| Key capabilities and owner-managed creation | https://apidocs.pearch.ai/reference/get_v1-api-key-capabilities and https://apidocs.pearch.ai/reference/post_v1-organization-member-api-key |
| Owner-managed team access | https://apidocs.pearch.ai/reference/get_v1-organization-members and https://apidocs.pearch.ai/reference/post_v1-organization-member-invite |
| Brief and structured requirements | https://apidocs.pearch.ai/docs/search-input and https://apidocs.pearch.ai/docs/requirements |
| Result evidence and filters | https://apidocs.pearch.ai/docs/result-quality and https://apidocs.pearch.ai/docs/how-filters-work |
| Search modes and defaults | https://apidocs.pearch.ai/docs/search-mode |
| Paid refresh and contacts | https://apidocs.pearch.ai/docs/real-time-profile-data and https://apidocs.pearch.ai/docs/contact-data |
| Continuation and async | https://apidocs.pearch.ai/docs/pagination and https://apidocs.pearch.ai/docs/asynchronous-search |
| Current pricing explanation | https://apidocs.pearch.ai/docs/credit-pricing |
| Feedback and help | https://apidocs.pearch.ai/docs/search-feedback and https://apidocs.pearch.ai/docs/get-help |

Use advertised MCP schemas for tool parameters even when a public API guide describes additional fields. If a current guide suggests resubmitting after a generic error, first establish whether the earlier request was accepted; an ambiguous transport outcome does not justify duplicate work.

Known drift observed on 2026-11-30: MCP describes Fast as its default while the direct API reference declares Pro and insights enabled; explicit plugin choices avoid that ambiguity. Some coding-agent guidance says there is no dedicated Open to Work filter, while the newer API reference includes open_to_work and sources. Those fields were not advertised by the connected search MCP. Do not tell customers the feature is universally absent or send API-only fields to MCP. Reconcile current contract/entitlement for their integration or escalate the conflict. Prefer current reference behavior over cached prose, but do not assume an undocumented deployed behavior from either.
