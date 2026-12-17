# Pearch for Claude

Pearch brings people and company research into Claude. Describe the people you
need in plain language or paste a job description, and Claude searches the
Pearch index, explains how each match fits, finds B2B companies and the right
people inside them, opens professional profiles and reopens your saved
searches.

The plugin connects Claude to the hosted Pearch MCP server
(`https://mcp.pearch.ai/mcp`) and adds skills that teach Claude to run searches
the way Pearch works best: clear requirements, small first searches, visible
credit costs, correct waiting for long searches, and contact details only when
you ask for them.

Pearch is for research and sourcing. The plugin does not send outreach
messages and does not make hiring decisions.

## Install

In Claude Code:

```
/plugin marketplace add Pearch-ai/pearch-claude-plugin
/plugin install pearch@pearch
```

## What's inside

| Component | What it does |
|---|---|
| MCP server `pearch` | Six tools: `search_people`, `get_search_status`, `list_searches`, `search_company_leads`, `get_profile`, `get_user_info` |
| Skill `candidate-sourcing` | Turns a role or job description into a people search, waits for long searches, pages and reopens results |
| Skill `company-leads` | Finds companies that match a profile and the relevant people inside them |
| Skill `profile-lookup` | Opens or enriches one person's profile by LinkedIn slug, email or search result |
| `/pearch:source` | Source candidates from criteria or a job description |
| `/pearch:leads` | Find companies and leads |
| `/pearch:credits` | Show your plan and remaining credits (free) |

## Requirements

- A Pearch account (sign up at [pearch.ai](https://pearch.ai)).
- On first use, Claude asks you to sign in to Pearch through OAuth with the
  Google account of your Pearch user. No API key goes into the plugin or the
  conversation.
- Searches and enrichment spend Pearch credits; searches are saved to your
  Pearch history. `get_search_status`, `list_searches` and `get_user_info` are
  free. Current prices are in each tool's description and at
  [pearch.ai/pricing](https://pearch.ai/pricing).

## Examples

- "Find 5 backend engineers in Berlin with production Go experience. Show the
  evidence for each requirement and don't reveal contact details."
- "Find 3 B2B SaaS companies in London with 50-200 employees and their head of
  data."
- "Reopen my last Pearch search and show the profile of the first result."

## Data and privacy

Search results come from Pearch's index of professional profiles built from
public web sources and licensed providers. Emails and phone numbers are
returned only when you request them and your account supports it.

- Privacy Policy: <https://pearch.ai/privacy-policy>
- People listed in Pearch can request removal of their profile and contact
  details at <https://pearch.ai/opt-out>, even if they are not Pearch customers.

The plugin itself stores nothing. Searches run on the Pearch service under
your account.

## Support and security

- Documentation: <https://apidocs.pearch.ai/docs/personal-agent>
- Support: <https://pearch.ai/contacts>
- MCP server source: <https://github.com/Pearch-ai/mcp_pearch>
- Report a security issue privately through <https://pearch.ai/contacts>
  rather than in a public issue.

## License

MIT, see [LICENSE](LICENSE).
