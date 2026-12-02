# Recolo setup

The same skill works in Claude Code, Codex, Pi, Cursor, OpenCode, and
Antigravity. Install it without enabling capture:

```sh
recolo skills install recolo                  # all supported agents
recolo skills install recolo --target claude  # one target
recolo skills install --dry-run
```

Targets are `claude`, `codex`, `pi`, `cursor`, `opencode`, and `antigravity`;
restart or reload the host afterward. Keep the `recolo` executable on its PATH.
Installation requires no API key; using memory requires configured workspace
access.

Configuration precedence is `--env`/`--key`, then `RECOLO_ENV`/`RECOLO_API_KEY`,
then the selected named context or `~/.recolo/config.yaml` (`environment:` and
`api_key:`). The environment (`dev`, `staging`, or `production`, the default)
selects a built-in API host. `RECOLO_URL` is not a CLI endpoint override.

```sh
recolo context list
recolo --context NAME status
recolo config init
```

`--context NAME` overrides `RECOLO_CONTEXT`, repository context defaults, and
the saved current context. `recolo context use NAME` changes the saved current
context; use it when that persistent switch is intended. Repository
`.recolo.yaml` holds context/project/agent names only, never credentials.
Launchers supply `RECOLO_ENV` and the key for their child processes.
