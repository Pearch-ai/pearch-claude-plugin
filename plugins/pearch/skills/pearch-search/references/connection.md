# Connection choice: OAuth or API key

Authentication belongs to the host connection, not to a search or onboarding stage. Recruiters as well as developers may use API keys. If the user's existing connection works, keep it: do not send a key-authenticated recruiter through OAuth merely because they chose personal search.

Use the user's chosen method when known. If the host is not connected and the method changes the next instruction, ask at most one question per reply: establish the host first, then the chosen authentication method if still needed. Never ask them to paste the key into chat. The remote endpoint is `https://mcp.pearch.ai/mcp` for both methods. Discover tools after connecting; once the operator has verified safe server responses, account/credits can be checked without a paid search.

## OAuth connection

Use the host's normal sign-in UI. Credentials and returned tokens stay in the host/server authentication flow. Do not request passwords or account API keys to complete sign-in. Pearch supports its account sign-in flow; do not assume every deployment is Google-only. Consult the selected host's current documentation.

## API-key connection, including personal recruiters

The host sends `Authorization: Bearer <API_KEY>` on the connection. Configure this in its protected credential/request-header UI or supported secret configuration. It is never an `api_key` tool argument and never part of a prompt, candidate export, error, support packet, or plugin archive. Do not switch identities or fall back to a shared/server key after a rejected key. A 401 is an authentication issue to resolve in connection settings, not permission to choose OAuth on the user's behalf.

Claude's current custom-connector guide documents **Request headers** for fixed credentials, and **No sign in** when a header is the only authentication. Use `Authorization` with the `Bearer` prefix when that header is available/approved in the current UI. This does not mean the Pearch server accepts unauthenticated calls: the header authenticates every request. If the host does not allow that header, explain the host limitation instead of putting a key in the URL or tool arguments. In a Team/Enterprise shared connector, everyone using that connector receives the configured key's access and workspace spending scope; confirm this is the intended shared workspace rather than presenting it as personal identity isolation.

### Claude Code with an API key

The bundled `.mcp.json` has no headers and uses OAuth. `/mcp` supports status, sign-in and server toggles; the official docs do not document API-key header entry there.

1. Supply `PEARCH_API_KEY` privately through your approved environment/secret mechanism before starting Claude Code. Never print it or put its value in a command, chat or config file.
2. In `/mcp`, disable the plugin-provided `plugin:pearch:pearch` server while keeping the skills enabled. This toggle is per project: check it in each project. Reuse an existing working key connection if present.
3. Otherwise, in a separate terminal, add a user-scoped definition with a literal placeholder:

```sh
claude mcp add-json --scope user pearch-key '{"type":"http","url":"https://mcp.pearch.ai/mcp","headers":{"Authorization":"Bearer ${PEARCH_API_KEY}"}}'
```

Single quotes prevent shell expansion. Restart Claude Code with that environment; inspect status in `/mcp` without displaying secrets. Keep only one active Pearch connection. Plugin servers are namespaced, so adding `pearch-key` does not override the bundled server.

JSON supports `${VAR}` and `${VAR:-default}` in headers. Do not use an empty/default credential or add a header to the bundle: that can send an empty Bearer value and break OAuth. Missing configuration is not successful authentication.

Sources checked 2026-12-01: [MCP configuration, scope, environment expansion and disabling servers](https://code.claude.com/docs/en/mcp), [plugin manifest and environment reference](https://code.claude.com/docs/en/plugins-reference). This path is documentation-verified; a live key connection was not tested for this release.

For local stdio Pearch servers, `PEARCH_API_KEY` belongs in the server environment. For product agents, the backend uses its workspace secret; end users need not perform personal OAuth. These are distinct host arrangements using the same tool schemas.

## Account flags and support

`user.is_oauth` describes the backend account. It is not evidence of the current connection method: an account created through OAuth can also use an API key. Safe `get_user_info` omits credentials by design; their absence is not a sign that authentication failed. Use tool success, the expected account/workspace and safe billing fields to establish readiness. Missing permissions or unknown prices remain unknown.

Official sources checked 2026-12-01: [Claude custom connectors](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp), [Claude Code MCP](https://code.claude.com/docs/en/mcp), [Pearch product-agent MCP](https://apidocs.pearch.ai/docs/product-agent-mcp). Recheck host-specific setup when used; no universal installation compatibility is claimed.
