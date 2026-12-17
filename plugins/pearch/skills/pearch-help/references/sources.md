# Public source map

These are navigation links, not an embedded product manual. Read the relevant page at the time of use. Without current access, disclose that verification is unavailable. Do not treat this list as a freshness guarantee.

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

MCP and direct API defaults (for example search mode and insights) can differ, so set them explicitly. Some fields exist only in the direct API; never send a field the connected MCP does not advertise, and do not tell users a feature is absent everywhere because the MCP lacks it. Reconcile current contract/entitlement for their integration or escalate the conflict. Prefer current reference behavior over cached prose, but do not assume an undocumented deployed behavior from either.
