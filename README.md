# Blake Technology Agent Plugins

Marketplace repository for Blake Technology agent plugins.

```text
https://github.com/electblake/agent-plugins
```

## Add The Marketplace

### Codex

```bash
codex plugin marketplace add electblake/agent-plugins
```

Pin a release or branch:

```bash
codex plugin marketplace add electblake/agent-plugins --ref main
```

Refresh later:

```bash
codex plugin marketplace upgrade blake-technology
```

### Claude Code

From inside Claude Code:

```text
/plugin marketplace add electblake/agent-plugins
```

Refresh later:

```text
/plugin marketplace update blake-technology
```

Remove later:

```text
/plugin marketplace remove blake-technology
```

### OpenClaw

Install from the GitHub marketplace:

```bash
openclaw plugins install <plugin-name> --marketplace electblake/agent-plugins
```

Equivalent URL form:

```bash
openclaw plugins install <plugin-name> --marketplace https://github.com/electblake/agent-plugins
```
