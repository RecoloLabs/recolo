# Commands

The full command reference lives at [docs.recolo.sh/cli](https://docs.recolo.sh/cli/overview), with one page per command group:

| Task | Reference |
| --- | --- |
| Sign in, contexts, keys | [Authentication](https://docs.recolo.sh/cli/authentication) |
| Connect coding tools, MCP, skills, diagnostics | [Setup](https://docs.recolo.sh/cli/setup) |
| Agents, identity, loading context | [Agents](https://docs.recolo.sh/cli/agents) |
| Memory records, search, todos, Inbox | [Memory](https://docs.recolo.sh/cli/memory) |
| Knowledge and versioned files | [Knowledge and files](https://docs.recolo.sh/cli/knowledge-and-files) |
| Projects and backups | [Projects and backups](https://docs.recolo.sh/cli/projects-and-backups) |
| Tool launchers, capture, sessions, resume | [Sessions](https://docs.recolo.sh/cli/sessions) |
| Config file and environment variables | [Configuration](https://docs.recolo.sh/cli/configuration) |

Every command also documents itself: `recolo <command> --help`.

## Scripts and CI

Add `--json` to any command for machine-readable output. In CI, provide a console API key through `RECOLO_API_KEY` from your secret store. [CI example](../examples/ci/recolo.yml).
