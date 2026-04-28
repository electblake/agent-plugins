# Research Summary

- Research Date: `2026-04-28`
- Topic: mise installation, dev tools, environments, and TOML tasks
- Official Version: Current online documentation snapshot from `mise.jdx.dev`

## Key Findings

- Windows installation is documented through Scoop, with Winget as an alternative.
- macOS installation is documented through Homebrew.
- `mise doctor` is the first troubleshooting command after installation or activation changes.
- `mise use <tool>@<version>` installs a tool and writes project config; `mise use -g` writes user-wide config.
- Manual `[tools]` edits should be followed by `mise install`.
- Environment variables can be managed in `[env]`, by `mise set`, and inspected with `mise env`.
- Prefer `env._.file`, `env._.path`, and `env._.source` directives for env files, paths, and scripts.
- TOML tasks support simple `[tasks]` command entries and detailed `[tasks.<name>]` tables with dependencies, env, shell behavior, file-backed commands, and platform-specific runs.

## Compatibility Notes

- Top-level `env_file`, `dotenv`, and `env_path` are deprecated and documented for removal in mise `2027.4.0`.
- TOML task template functions are deprecated and documented for removal in mise `2026.11.0`; use `usage` for arguments.
- The docs `llms.txt` probe returned `404`, so this bundle mirrors the four requested documentation pages directly.
