# Mise Official Sources

Research mirrored on `2026-04-28` with `research-mirror`.

## Source URLs

- Installation: https://mise.jdx.dev/installing-mise.html
- Dev tools: https://mise.jdx.dev/dev-tools/
- Environment variables: https://mise.jdx.dev/environments/
- TOML tasks: https://mise.jdx.dev/tasks/toml-tasks.html

## Plugin Reference Bundle

Mirrored copies live in:

- `plugins/context-toolkit/references/mise/2026-04-28/mise.jdx.dev/installing-mise.md`
- `plugins/context-toolkit/references/mise/2026-04-28/mise.jdx.dev/dev-tools/index.md`
- `plugins/context-toolkit/references/mise/2026-04-28/mise.jdx.dev/environments/index.md`
- `plugins/context-toolkit/references/mise/2026-04-28/mise.jdx.dev/tasks/toml-tasks.md`

The same snapshot is also preserved in the project research bundle at `.agents/references/mise/2026-04-28/`.

## Key Commands

```powershell
mise --version
mise doctor
mise use node@26
mise use python@3.12
mise install
mise set NODE_ENV=development
mise env --json
mise tasks ls
mise run test
```

## Notes

- Use `mise use <tool>@<version>` for project tool versions; use `mise use -g` only when the user asks for user-wide defaults.
- After manually editing `[tools]`, run `mise install`.
- Use `[env]` or `mise set` for environment variables.
- Prefer `env._.file`, `env._.path`, and `env._.source` directives. Older top-level `env_file`, `dotenv`, and `env_path` settings are deprecated and documented for removal in mise `2027.4.0`.
- TOML task template functions are deprecated and documented for removal in mise `2026.11.0`; prefer the `usage` interface for task arguments.
