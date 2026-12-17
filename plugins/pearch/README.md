# Pearch for Claude

Pearch brings people search into Claude. Describe who you need, or paste a job
description, and Claude runs a Pearch search, shows the evidence behind every
candidate and keeps credit costs visible. Developers can use the same plugin
to add Pearch to their own product through the Pearch API or MCP.

Pearch is for research and sourcing. The plugin does not send outreach
messages and does not make hiring decisions.

## Install

In Claude Code:

```
/plugin marketplace add Pearch-ai/pearch-claude-plugin
/plugin install pearch@pearch
```

On first use, sign in to Pearch through the OAuth prompt (`/mcp` shows the
connection status). You need a Pearch account; sign up at
[pearch.ai](https://pearch.ai).

## Skills

| Skill | Use it to |
|---|---|
| `pearch-start` | Get started: connect your assistant, or choose an API/MCP integration path for your product. Try "Help me start using Pearch". |
| `pearch-search` | Run or refine a people search, explain the evidence, continue a saved search or recover a pending one without paying twice. |
| `pearch-integrate` | Add Pearch to a product's backend through the API, or to a product agent through MCP, in the existing stack. |
| `pearch-help` | Resolve setup, search-quality, async or contact-data questions, or prepare a support draft when the answer is unknown. |

In Claude Code you can also call them directly, for example
`/pearch:pearch-search`.

## How searches work

- **Free calibration first.** The first search (and any search when your
  credits are zero or unknown) is a free sample of five masked candidates with
  Pearch's per-criterion assessment, so you can judge relevance before spending
  credits.
- **Evidence cards.** Each candidate shows current role and company with start
  date, total experience, dated quotes from their experience that support your
  must-have criteria, Pearch's assessment marked supported / contradicted /
  unknown, the main gap, and the profile photo when one is returned.
- **Clear costs.** After a useful calibration Claude offers a paid rerun of the
  same brief to get names and profile links, using your account's pricing. It
  states the cost before spending and does not reveal contacts or refresh
  profiles unless you ask.
- **No duplicate charges.** Long searches are followed by their saved ID
  instead of being started again. An optional local credit ledger
  (`skills/pearch-search/scripts/budget.py`, Python, no network) helps track a
  total budget across several searches.

## Connecting with an API key instead of OAuth

The bundled connection uses OAuth. To use a Pearch API key in Claude Code, keep
the key in your environment as `PEARCH_API_KEY`, disable the plugin's
`plugin:pearch:pearch` server in `/mcp`, and add a user-scoped server whose
header reads the key from the environment:

```sh
claude mcp add-json --scope user pearch-key '{"type":"http","url":"https://mcp.pearch.ai/mcp","headers":{"Authorization":"Bearer ${PEARCH_API_KEY}"}}'
```

Never paste a key into the chat or into tool arguments. Details are in
`skills/pearch-start/references/connection.md`.

For developers, `skills/pearch-integrate/scripts/connection_check.py` checks a
backend's `PEARCH_API_KEY` with one free account request to
`https://api.pearch.ai/v1/user` and prints only a short safe summary (Python
3.10+, standard library only). Without `--check-connection` it only checks that
the variable is set.

## Data and privacy

Search results come from Pearch's index of professional profiles built from
public web sources and licensed providers. Emails and phone numbers are
returned only when you request them and your account supports it. The plugin
itself stores nothing; searches run on the Pearch service under your account
and are saved to your search history.

- Privacy Policy: <https://pearch.ai/privacy-policy>
- Terms of Service: <https://pearch.ai/tos>
- People listed in Pearch can request removal of their profile and contact
  details at <https://pearch.ai/opt-out>, even if they are not Pearch customers.

## Support and security

- Documentation: <https://apidocs.pearch.ai/docs/personal-agent>
- Support: <https://pearch.ai/contacts>
- Support requests prepared by `pearch-help` are drafts for you to send; the
  plugin does not send them.
- Report a security issue privately through <https://pearch.ai/contacts>
  rather than in a public issue.

## License

MIT, see [LICENSE](LICENSE).
