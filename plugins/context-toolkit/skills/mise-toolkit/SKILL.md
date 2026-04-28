---
name: mise-toolkit
description: Install, verify, configure, and use mise from the command line for project toolchains. Use when Codex needs to install mise on Windows or macOS, check or install dev tools, edit mise.toml [tools], manage mise environment variables, define TOML tasks, troubleshoot mise doctor output, or prefer reliable mise CLI commands alongside the mise MCP server.
---

# Mise Toolkit

## Overview

Use this skill for mise CLI workflows: installation, activation checks, tool versions, environment variables, and TOML tasks. Prefer the `mise` command for changes; use the mise MCP server as a companion for inspection or client-integrated tool access.

Official source snapshots for this skill are indexed in `references/mise-official-sources.md`.

## First Checks

Start by checking whether mise is already available:

```powershell
mise --version
mise doctor
```

If `mise` is missing, install it before editing `mise.toml`. If `mise` exists but behavior looks wrong, run `mise doctor` and inspect activation, PATH, shell profile, and trusted config status before changing project files.

Use project configuration by default. Only use global configuration commands such as `mise use -g` when the user explicitly asks for user-wide defaults.

## Install Mise

### Windows

Prefer Scoop when available:

```powershell
scoop install mise
```

Winget is a documented alternative:

```powershell
winget install jdx.mise
```

For PowerShell activation, add the official activation line to the user's PowerShell profile only when activation setup is requested:

```powershell
(&mise activate pwsh) | Out-String | Invoke-Expression
```

After installing or changing activation, open a new shell or reload the profile, then run:

```powershell
mise --version
mise doctor
```

### macOS

Prefer Homebrew:

```bash
brew install mise
```

Then configure activation for the user's shell when requested:

```bash
echo 'eval "$(mise activate zsh)"' >> "${ZDOTDIR-$HOME}/.zshrc"
echo 'eval "$(mise activate bash)"' >> ~/.bashrc
echo 'mise activate fish | source' >> ~/.config/fish/config.fish
```

Use the activation command that matches the actual shell. Verify with:

```bash
mise --version
mise doctor
```

## Manage Dev Tools

Use `mise use` to add or update project tool versions because it installs the requested tool and updates `mise.toml`:

```powershell
mise use node@26
mise use python@3.12
```

Equivalent `mise.toml`:

```toml
[tools]
node = "26"
python = "3.12"
```

After manual edits to `[tools]`, install the configured tools:

```powershell
mise install
```

Install specific tools without setting them in config when that is what the user asks for:

```powershell
mise install node@20.0.0
mise install node@20
mise install node
```

Run one-off commands with temporary tools:

```powershell
mise x python@3.12 -- python --version
mise x -- node -v
```

Use OS-specific tool entries when a config must support more than one platform:

```toml
[tools]
"node" = { version = "26", os = ["linux", "macos", "windows"] }
"cargo-binstall" = { version = "latest", os = ["linux", "macos"] }
```

## Manage Environment Variables

Prefer `[env]` in `mise.toml` for project environment values:

```toml
[env]
NODE_ENV = "development"
```

Use `mise set` and `mise unset` for CLI-managed changes:

```powershell
mise set NODE_ENV=development
mise set
mise unset NODE_ENV
```

Set a variable to `false` to unset it:

```toml
[env]
NODE_ENV = false
```

Use env directive keys for files, paths, and source scripts:

```toml
[env]
_.file = ".env"
_.path = ["./node_modules/.bin"]
```

Do not write secrets directly into shared config. Prefer required variables, env files, or user-specific config, and redact sensitive patterns:

```toml
[env]
DATABASE_URL = { required = true }
API_TOKEN = { required = "Set API_TOKEN before running tasks" }

[settings]
redactions = ["SECRET_*", "*_TOKEN", "PASSWORD"]
```

Inspect the active environment with:

```powershell
mise env --json
mise env --dotenv
mise env --redacted
mise env --values
```

## TOML Tasks

Use `[tasks]` for simple commands:

```toml
[tasks]
build = "npm run build"
test = "npm test"
```

Use task tables when the task needs metadata, dependencies, environment, shell behavior, or platform-specific commands:

```toml
[tasks.test]
description = "Run the test suite"
run = "npm test"
dir = "{{cwd}}"
depends = ["build"]
env = { NODE_ENV = "test" }
```

Use arrays for ordered command lists:

```toml
[tasks.verify]
description = "Run checks"
run = [
  "npm run lint",
  "npm test",
]
```

Use platform-specific task commands when needed:

```toml
[tasks.test]
run = "npm test"
run_windows = "npm test -- --runInBand"
```

For task arguments, prefer the documented `usage` interface over deprecated template functions:

```toml
[tasks.test-file]
description = "Run a single test file"
usage = '''
arg "<file>" "Test file to run"
'''
run = "npm test -- ${usage_file}"
```

List and run tasks with:

```powershell
mise tasks ls
mise run
mise run test
```

## Workflow

1. Verify `mise --version` and `mise doctor`.
2. Install mise if needed, using Windows or macOS instructions above.
3. Read existing `mise.toml`, `.mise.toml`, `.tool-versions`, and relevant package files before editing.
4. Use `mise use <tool>@<version>` for project tool versions, or edit `[tools]` and run `mise install`.
5. Use `[env]`, `mise set`, and `mise env` for environment variables.
6. Add `[tasks]` entries for repeatable commands, then verify with `mise tasks ls` and `mise run <task>`.
7. Run the relevant project command through mise before finishing.
