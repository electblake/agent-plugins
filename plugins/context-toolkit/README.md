# Context Toolkit

Project plugin for Blake Technology context workflows: documentation research, Markdown capture and conversion, current-doc lookup, browser automation, repository packing, environment tooling, and web search.

## Project Resources

- `.codex-plugin/plugin.json`: Codex plugin manifest for `context-toolkit`.
- `.mcp.json`: direct MCP server configuration.
- `claude/CLAUDE.md`: Claude-facing usage guidance for the bundled skills and MCP servers.
- `skills/research-mirror/`: dated research bundle workflow for official documentation and source mirroring.
- `skills/pure-md/`: pure.md web-to-Markdown capture workflow and PowerShell downloader.
- `skills/markitdown-mcp/`: guidance for Microsoft MarkItDown MCP document conversion.
- `skills/mise-toolkit/`: mise CLI workflow for installation, tool versions, env vars, and TOML tasks.

## Skills

| Skill | Use When | Main Files |
| --- | --- | --- |
| `research-mirror` | Mirror official docs, APIs, changelogs, release notes, specs, and preserved fixtures into `.agents/references/<topic>/<YYYY-MM-DD>/`. | `skills/research-mirror/SKILL.md`, `skills/research-mirror/scripts/` |
| `pure-md` | Capture web pages as Markdown snapshots through pure.md. | `skills/pure-md/SKILL.md`, `skills/pure-md/Invoke-PureMd.ps1`, `skills/pure-md/openapi.json` |
| `markitdown-mcp` | Convert files, URLs, and data URIs into Markdown through the MarkItDown MCP server. | `skills/markitdown-mcp/SKILL.md` |
| `mise-toolkit` | Install and verify mise, manage project tools through `mise.toml`, configure env vars, and define TOML tasks with the mise CLI. | `skills/mise-toolkit/SKILL.md`, `skills/mise-toolkit/references/mise-official-sources.md` |

## MCP Servers

The plugin uses direct MCP server commands. It does not wrap these through `mcpm`.

| Server | Command | Environment | Server Link |
| --- | --- | --- | --- |
| `context7` | `npx -y @upstash/context7-mcp@latest` | None | [upstash/context7](https://github.com/upstash/context7) |
| `mise` | `mise mcp` | `MISE_EXPERIMENTAL=1` | [mise MCP documentation](https://mise.jdx.dev/mcp.html) |
| `playwright` | `npx @playwright/mcp@latest` | None | [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) |
| `repomix` | `repomix --mcp` | None | [yamadashy/repomix](https://github.com/yamadashy/repomix) |
| `web_search` | `uvx kagimcp` | `KAGI_API_KEY=${KAGI_API_KEY}` | [kagisearch/kagimcp](https://github.com/kagisearch/kagimcp) |
| `markitdown` | `uvx markitdown-mcp` | None | [Microsoft MarkItDown MCP](https://github.com/microsoft/markitdown/tree/main/packages/markitdown-mcp) |

## MCP Configuration

```json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp@latest"]
    },
    "mise": {
      "command": "mise",
      "args": ["mcp"],
      "env": { "MISE_EXPERIMENTAL": "1" }
    },
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest"]
    },
    "repomix": {
      "command": "repomix",
      "args": ["--mcp"]
    },
    "web_search": {
      "command": "uvx",
      "args": ["kagimcp"],
      "env": { "KAGI_API_KEY": "${KAGI_API_KEY}" }
    },
    "markitdown": {
      "command": "uvx",
      "args": ["markitdown-mcp"]
    }
  }
}
```

## Notes

- The project marketplace lives at `.agents/plugins/marketplace.json` and is named `Blake Technology`.
- `repomix` is included only as a direct MCP server.
- MarkItDown-MCP exposes `convert_to_markdown(uri)` for supported `http:`, `https:`, `file:`, and `data:` URIs. Treat file and remote URI conversion as sensitive because the server can access resources available to its process.
