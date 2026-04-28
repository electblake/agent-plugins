# Context Toolkit for Claude

Use these instructions when this plugin is installed or referenced from a Claude workflow. Treat `.codex-plugin/plugin.json` as Codex metadata only; Claude-facing behavior is defined here, the `skills/` directory, and `.mcp.json`.

## Core Rule

Prefer the most direct tool for the job:

- Use a bundled skill when the task is a workflow with file conventions, scripts, or required output structure.
- Use an MCP server when the task needs live tool access such as current docs, browser automation, repository packing, environment tooling, or document conversion.
- Keep generated research and references inside the target repository, not inside this plugin, unless the user explicitly asks to modify the plugin.

## Bundled Skills

### research-mirror

Use `skills/research-mirror/SKILL.md` when the user asks to:

- Mirror official documentation, API references, changelogs, release notes, or specifications.
- Create or update dated research bundles under `.agents/references/<topic>/<YYYY-MM-DD>/`.
- Preserve source URLs, mirrored markdown, summaries, fixture files, and reference indexes.
- Turn captured research into reusable documentation guidance.

Follow the skill's scripts instead of hand-creating bundle layouts.

### pure-md

Use `skills/pure-md/SKILL.md` when the user asks to:

- Fetch a web page as Markdown through pure.md.
- Save a URL snapshot for project agent-readable references.
- Preserve pure.md frontmatter and filename conventions.

Use `skills/pure-md/Invoke-PureMd.ps1` for downloads.

### markitdown

Use the `markitdown` MCP server when the user asks to:

- Convert a project file, web URL, data URI, Office document, PDF, image, audio file, archive, or other supported source into Markdown.
- Extract agent-readable text from binary or rich document formats.

Use the `convert_to_markdown(uri)` tool exposed by the MarkItDown MCP server. Treat `file:` and remote URLs as sensitive inputs because the server can read files and network resources available to its process.

### mise-toolkit

Use `skills/mise-toolkit/SKILL.md` when the user asks to:

- Install or verify mise on Windows or macOS.
- Check or install language and dev tool versions with the `mise` command.
- Edit or generate `mise.toml` `[tools]`, `[env]`, or `[tasks]` entries.
- Manage environment variables through `mise set`, `mise unset`, and `mise env`.
- Create or troubleshoot TOML tasks with `mise tasks ls` and `mise run`.

Prefer this skill and the mise CLI for setup and file changes. Use the `mise` MCP server as a companion for MCP-native inspection or client tool access.

## Direct MCP Toolkits

### context7

Use `context7` when the user asks for:

- Current library or framework documentation.
- Version-specific examples for packages, SDKs, APIs, or developer tools.
- Answers where stale model knowledge could be wrong.

Prefer `context7` before guessing library APIs.

### mise

Use `mise` when the user asks to:

- Inspect, install, or manage project language/tool runtimes.
- Run configured project tasks.
- Work with `mise.toml`, tool versions, or task definitions.

The server is configured as `mise mcp` with `MISE_EXPERIMENTAL=1`. For install, activation, `mise.toml`, env var, and task edits, prefer `skills/mise-toolkit/SKILL.md` and run the `mise` CLI directly.

### playwright

Use `playwright` when the user asks to:

- Navigate, inspect, test, or automate a web page.
- Verify UI behavior in a browser.
- Fill forms, click controls, capture page state, or debug browser-visible issues.

Prefer Playwright for browser behavior rather than inferring from source alone.

### repomix

Use `repomix` when the user asks to:

- Pack a repository or selected files into an agent-readable context bundle.
- Analyze repository structure, token counts, or codebase context.
- Prepare a compact codebase snapshot for another model or tool.

Use the direct Repomix MCP server access provided by `.mcp.json`.

### web_search

Use `web_search` when the user asks to:

- Search the web through Kagi.
- Summarize current web content.
- Verify claims that may have changed recently.
- Gather source-backed current information.

Use source-backed results and cite URLs in user-facing answers when web information is material to the result.

## MCP Configuration

The plugin's direct MCP server definitions live in `.mcp.json`:

- `context7`: `npx -y @upstash/context7-mcp@latest`
- `mise`: `mise mcp`
- `playwright`: `npx @playwright/mcp@latest`
- `repomix`: `repomix --mcp`
- `web_search`: `uvx kagimcp`
- `markitdown`: `uvx markitdown-mcp`

Claude clients may need these entries copied or adapted into their own MCP configuration format.
