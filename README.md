# Pearch plugins for Claude

This repository is the Claude plugin marketplace for [Pearch.ai](https://pearch.ai).
It currently holds one plugin, **pearch**, which brings people search into
Claude: a free calibration search with full evidence cards, paid searches with
clear credit costs, continuation of saved searches, and a guided path for
developers who add Pearch to their own product through the API or MCP.

## Install in Claude Code

```
/plugin marketplace add Pearch-ai/pearch-claude-plugin
/plugin install pearch@pearch
```

On first use Claude asks you to sign in to Pearch through OAuth. You need a
Pearch account; searches and enrichment spend Pearch credits.

See [plugins/pearch/README.md](plugins/pearch/README.md) for what the plugin
includes, examples, data handling and support.

## Repository layout

```
.claude-plugin/marketplace.json   marketplace catalog
plugins/pearch/                   the pearch plugin
```

The plugin connects to the hosted Pearch MCP server at
`https://mcp.pearch.ai/mcp`. Its source is
[Pearch-ai/mcp_pearch](https://github.com/Pearch-ai/mcp_pearch).

## License

MIT, see [LICENSE](LICENSE).
