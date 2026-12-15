# MCP client configuration

Recolo's MCP endpoint is `https://api.recolo.sh/mcp`. It exposes 24 tools for agents, memory, files, learnings, and sessions.

The fastest route is `recolo mcp install`, which edits the config of every supported tool on this machine. These files show the same entries for setting things up by hand.

The [billing-service walkthrough](../../docs/getting-started.md#pick-it-up-in-codex) shows how to connect Codex and retrieve a saved decision.

| File | Where it goes | Sign-in |
| --- | --- | --- |
| [`claude-code.json`](./claude-code.json) | `~/.claude.json` | Open `/mcp` and authenticate with Recolo |
| [`codex.toml`](./codex.toml) | `~/.codex/config.toml` | Run `codex mcp login recolo` |
| [`cursor.json`](./cursor.json) | `~/.cursor/mcp.json` or `.cursor/mcp.json` | Browser (OAuth) |
| [`opencode.json`](./opencode.json) | `~/.config/opencode/opencode.json` | Run `opencode mcp auth recolo` |
| [`antigravity.json`](./antigravity.json) | `~/.gemini/config/mcp_config.json` | Open MCP Servers and authenticate with Recolo |

In Copilot CLI, use `/mcp add` to add `https://api.recolo.sh/mcp` as a remote HTTP server named `recolo`, then run `/mcp auth recolo`.

For unattended use or read-only access, run `recolo mcp install --key-env RECOLO_API_KEY` and set that variable in the environment that starts the client. See the [MCP guide](https://docs.recolo.sh/mcp#api-key-fallback).
