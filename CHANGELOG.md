# Changelog

## 0.1.6

Initial release.

Site: https://recolo.sh
GitHub: https://github.com/RecoloLabs/recolo
X: https://x.com/recoloAI
LinkedIn: https://www.linkedin.com/company/recololabs/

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
