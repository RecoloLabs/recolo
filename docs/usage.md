# Working with Recolo

Use `recolo <command> --help` for the flags supported by your installed version.

## Agents and memory

```bash
recolo agents
recolo agents get recall-worker
recolo agents load recall-worker
recolo agents files recall-worker
recolo agents file recall-worker memory.md
recolo search "request handler" --limit 5
```

`load` returns identity, active preferences, memory, recent daily logs, and a knowledge index. Reference documents are indexed rather than expanded into every load.

For a dated decision:

```bash
recolo agents remember recall-worker \
  "Worker retry tests passed." --section decisions --origin owner
```

Add `--long-term` for memory that should stay relevant across future sessions. Specify the origin: `owner` for a direct human statement, `agent` for an assistant's conclusion, and `untrusted` for copied material. Keep untrusted content out of long-term memory.

## Workspace scope

```bash
recolo status
recolo context list
recolo --context NAME status
```

A named context selects a configured workspace connection. A repository's `.recolo.yaml` can set context, project, and agent defaults; it must not contain a key. Check `status` before a write in an unfamiliar directory.

The CLI uses the production environment by default. Configuration comes from command flags, environment variables, the selected context, and the saved config. `RECOLO_CONFIG` selects a different config file.

## Session capture

Capture records a coding tool's activity. It does not by itself save decisions into agent memory or load agent context.

```bash
recolo claude --dry-run
recolo claude --capture-agent recall-worker
recolo claude capture status
recolo claude capture disable
```

Claude Code, Codex, Pi, OpenCode, Cursor, GitHub Copilot, and Antigravity have capture integrations. Their mechanisms differ; use the selected tool's help and capture status. Claude's hooks and OpenCode's plugin persist after the launch that installed them. [Capture examples](../examples/capture/README.md).

For a single Recolo-managed launch without capture:

```bash
recolo claude --no-capture
```

Inspect sessions through `recolo conversations list`, `recolo conversations get ID`, or `recolo ui`.

## Scripts and CI

```bash
recolo agents --json
recolo agents load recall-worker --json
recolo search "request handler" --limit 5 --json
```

`--json` writes one machine-readable result to stdout and sends notices to stderr. Failures exit nonzero. Lists support `--limit`, `--offset`, and `--all`. Check pagination before treating a result as exhaustive.

Supply a CI key through a secret environment variable such as `RECOLO_API_KEY`. Use read access for inspection. The [CI example](../examples/ci/recolo.yml) exports context; it does not execute a coding agent.

## Command map

| Task | Commands |
| --- | --- |
| Agents | `agents` |
| Memory and todos | `memory`, `search` |
| Workspace content | `projects`, `files`, `knowledge` |
| Sessions | `conversations` |
| Diagnostics and access | `status`, `me`, `doctor`, `config`, `context` |
| Capture and integrations | `claude`, `codex`, `cursor`, `opencode`, `copilot`, `antigravity`, `pi`, `mcp` |
| Operations | `backups`, `devices`, `telemetry`, `queue`, `endpoint`, `supervisor` |
| Local interface | `ui`, `skills`, `completion` |

`recolo ui --no-tui` prints the workspace without a full-screen terminal interface. Scripts should use the individual commands' JSON output.
