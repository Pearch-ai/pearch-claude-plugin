# Integration workflow

Use current product-integration, API-setup or product-agent-MCP guides from the source map. Discover current contracts before generating exact fields or routes. Never fabricate a REST route from an MCP tool name.

For the full company-owner → developer → working-product journey, follow [developer setup](developer-setup.md). Apply [search experience](search-experience.md) to request review, defaults, pricing and result rendering. Current public key-management API capabilities do not establish availability of a secure MCP provisioning tool.

1. Inspect the existing stack, auth handling and intended user experience when workspace access exists. Otherwise request only the needed language/runtime and return an integration brief.
2. Distinguish where the agent runs. A personal assistant uses the host's Pearch OAuth or API-key connection; follow [connection choice](connection.md) and retain an existing working method. A product's backend uses its workspace API key for both direct API and product-agent MCP. For product MCP, the current guide specifies Streamable HTTP to `https://mcp.pearch.ai/mcp` with server-side `Authorization: Bearer <API_KEY>`; keep the actual value in secret configuration, never the browser or chat. End users of that product need not each have a Pearch account. Recheck the current guide for exact setup. Discover tool schemas; expose only needed tools. Keep stage-specific instructions in the plugin.
3. Implement a minimal request with explicit options, a persistent task/thread identifier, bounded status checks, cancellation/timeouts appropriate to the app, and user-visible pending/error states. A client timeout does not establish backend failure; recover before resubmitting. Do not log authorization headers or raw account/error payloads.
4. Present evidence and unknowns, including pagination and contact-data limitations. Add a support handoff that carries the relevant sanitized context.
5. Test request mapping, credentials absent from client/log output, pending → completed, lost-response recovery, failed auth, unsupported fields and repeated-click duplicate prevention. Use synthetic fixtures until an authorized live smoke test is possible.

Report exactly which files changed and which tests executed. If the host lacks file execution, provide a ready-to-implement contract and clearly mark it unexecuted. Integration completion is a working slice, not a block of sample code or a successful OAuth screen.

For a small setup question, answer that question first with one next action. Do not respond with a full architecture and testing plan unless the user requested implementation or that level of detail.
