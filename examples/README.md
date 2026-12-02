# Examples

Starting points, not generated config. Adjust before use; every file here is safe to read in full.

| Directory | What it shows |
| --- | --- |
| [`capture/`](./capture/) | The hooks `recolo claude` writes into Claude Code's `settings.json` to forward a session |
| [`api/`](./api/) | Shell scripts that call the Recolo API directly, for machines without the CLI |
| [`config/`](./config/) | User configuration in `~/.recolo/config.yaml` and project defaults in a repository's `.recolo.yaml` |
| [`ci/`](./ci/) | A GitHub Actions workflow that reads agents from CI |
| [`mcp/`](./mcp/) | MCP server entries for Claude Code, Codex, Cursor, and OpenCode |
| [`instructions/`](./instructions/) | An `AGENTS.md` / `CLAUDE.md` snippet that tells a coding agent to load and save Recolo memory |

The API reference lives at [docs.recolo.sh](https://docs.recolo.sh). Agent memory and workspace data are also available over HTTP with an `X-API-KEY` header.
