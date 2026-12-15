# Recolo setup

The same skill works in Claude Code, Codex, Pi, Cursor, GitHub Copilot CLI,
OpenCode, and Antigravity. Use `recolo setup --target copilot` to set up capture
and memory for Copilot CLI. To install only the skill:

```sh
recolo skills install recolo                  # all supported agents
recolo skills install recolo --target claude  # one target
recolo skills install --dry-run
```

Targets are `claude`, `codex`, `pi`, `cursor`, `copilot`, `opencode`, and
`antigravity`. Restart or reload the host afterward. Keep the `recolo`
executable on its PATH. Installing a skill works offline. Using memory
requires workspace access.

Configuration precedence is `--env`/`--key`, then `RECOLO_ENV`/`RECOLO_API_KEY`,
then the saved credential in `~/.recolo/config.yaml` or an existing saved
context. The environment (`dev`, `staging`, or `production`, the default)
selects a built-in API host. `RECOLO_URL` is not a CLI endpoint override.

```sh
recolo api-login
recolo status
```

Each API key belongs to one workspace. Credentials belong in user configuration.
Launchers supply `RECOLO_ENV` and the key for their child processes.
