# MCP client configuration

Recolo's MCP endpoint is `https://api.recolo.sh/mcp`. It exposes 24 tools for agents, memory, files, learnings, and sessions.

The fastest route is `recolo mcp install`, which edits the config of every supported tool on this machine. These files show the same entries for setting things up by hand.

| File | Where it goes | Sign-in |
| --- | --- | --- |
| [`claude-code.json`](./claude-code.json) | `~/.claude.json`, or run `claude mcp add --transport http recolo https://api.recolo.sh/mcp` | Browser (OAuth) on first connect |
| [`codex.toml`](./codex.toml) | `~/.codex/config.toml` | API key from `RECOLO_API_KEY` |
| [`cursor.json`](./cursor.json) | `~/.cursor/mcp.json` or `.cursor/mcp.json` | Browser (OAuth) |
| [`opencode.json`](./opencode.json) | `~/.config/opencode/opencode.json` | Browser (OAuth) |

To use an API key instead of browser sign-in, add a header that reads it from the environment, for example `"headers": { "X-API-KEY": "${RECOLO_API_KEY}" }`. Never paste the key into the file. [MCP guide and tool list](https://docs.recolo.sh/mcp).
