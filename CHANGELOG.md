# Changelog

## 0.1.5

- `recolo` on its own opens a welcome dashboard: what the CLI does and what this machine is set up for.
- First run on a new machine is one path: sign in, detect the coding tools, then install the Recolo skill and session capture for the ones you approve. `recolo setup` reviews and repairs that later.
- `recolo check` reports what is wrong with capture and applies the fixes you approve.
- `recolo inbox` reviews what extraction proposed: approve to write it into memory, reject with a reason so Recolo proposes fewer like it next time.
- `recolo memory archive <id>` and `recolo memory unarchive <id>` take entries out of `memory.md`, the day files and search without deleting them. `recolo memory list --archived true` shows them.
- `recolo agents load` opens with a briefing of recent sessions, and `recolo agents export` exports agents in parallel.
- `recolo upgrade` replaces the binary in place.
- Memory, knowledge and files use plain command names.
- Session delivery no longer discards the queue when the API answers an empty 500, and the delivery cursor stays consistent with the staging directory after a partial flush.
- Release builds use Go 1.27 and garble 0.18.

## 0.1.4

Initial public release.

- Recolo gives coding agents persistent memory. Sessions from Claude Code, Codex, Cursor, OpenCode, Pi, GitHub Copilot and Antigravity are captured and turned into memory your next session starts with.
- `recolo login` connects a machine, `recolo setup` installs the Recolo skill and session capture for the tools it finds, and `recolo doctor` verifies the result.
- Agents, memory records, todos, search and the inbox are available in the console and from the CLI.

## 0.1.0

Initial release.

- Sign in with `recolo login`: approve the machine in your browser and the CLI keeps a seven-day session key. `recolo config init` and named contexts cover console API keys and several workspaces.
- `recolo setup` finds the coding tools on your machine, shows a plan, and installs the Recolo skill and session capture for the ones you approve. `recolo check` and `recolo doctor` verify the result.
- Session capture for Claude Code, Codex, Cursor, OpenCode, Pi, GitHub Copilot, and Antigravity, with launchers such as `recolo claude`, a local queue that retries delivery, and `recolo resume` to reopen a captured session in its tool.
- `recolo inbox` to review what sessions taught: approve or reject pending learnings.
- Agents: create, update, inspect, load, export, edit individual files, remove, and restore from backups. Agent files follow the native-agent schema 1 layout (`agent.yml`, `soul.md`, `agents.md`, `user.md`, `memory.md`, daily logs, and `knowledge/`).
- Memory records with version history, revert, todos, and daily-log entries.
- Search memory (`recolo memory search`), files (`recolo files search`), and captured sessions (`recolo conversations search`).
- Projects, versioned files, and knowledge documents.
- `recolo mcp install` adds the Recolo MCP server to Claude Code, Codex, OpenCode, and Antigravity.
- Bundled skills installed with `recolo skills install`.
- Device and telemetry views, `--json` output, and shell completion.
