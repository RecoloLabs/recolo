# Recolo

**Self-improving memory for coding agents.** Recolo captures your coding sessions, learns the decisions, preferences, and lessons in them, and hands that memory to the next session, in whichever tool you open.

[![Docs](https://img.shields.io/badge/docs-docs.recolo.sh-006A4E?style=flat-square)](https://docs.recolo.sh/?utm_source=github&utm_medium=readme) [![Release](https://img.shields.io/github/v/release/RecoloLabs/recolo?style=flat-square&color=006A4E)](https://github.com/RecoloLabs/recolo/releases/latest) ![Platforms](https://img.shields.io/badge/macOS%20%7C%20Linux%20%7C%20Windows-amd64%20%7C%20arm64-555?style=flat-square)

[Create a free account](https://console.recolo.sh/auth/signup?utm_source=github&utm_medium=readme) · [Documentation](https://docs.recolo.sh/?utm_source=github&utm_medium=readme) · [Examples](./examples/README.md) · [Changelog](./CHANGELOG.md)

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/hero-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="./assets/hero-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
  <img src="./assets/hero-light.svg" alt="Recolo saves the decision to keep retries outside the request handler. A later session loads the same agent and reads that decision from memory.md." width="1280">
</picture>

## Install

With Node.js and npm installed, run this on macOS, Linux, or Windows.

```bash
npm i -g @recolo/recolo
```

### Install without npm

<!-- recolo:install:start -->
**macOS and Linux**

```bash
curl -fsSL https://recolo.sh/install.sh | bash
```

**Windows PowerShell**

```powershell
irm https://recolo.sh/install.ps1 | iex
```

The installer selects your platform and checks the archive against `checksums.txt` when available. [Manual downloads](https://github.com/RecoloLabs/recolo/releases/latest) · [Other installation options](./docs/installation.md)
<!-- recolo:install:end -->

## Start in two minutes

```bash
recolo login     # opens the browser: sign in or create a free account, approve this machine
recolo setup     # finds your coding tools, shows a plan, installs capture and the Recolo skill
```

Then open your coding tool and work as usual. That's the whole setup.

**Using Claude Code?** You can also install Recolo as a plugin from inside Claude Code:

```text
/plugin install recolo --marketplace RecoloLabs/recolo
```

The plugin adds the Recolo skill and the Recolo MCP server. Session capture still comes from `recolo setup`.

## How it works

1. **Capture.** Each session you run in a connected tool is recorded to your workspace: prompts, replies, and tool calls.
2. **Learn.** Open a session in the [console](https://console.recolo.sh/?utm_source=github&utm_medium=readme) and choose **Extract learnings**. Recolo files what the session taught. Clear, important items go straight into memory. The rest wait in the **Inbox** for you to approve or reject.
3. **Remember.** Memory is organized into facts, preferences, decisions, open threads, skills, and lessons, with full version history.
4. **Reuse.** When the next session starts, the agent loads that memory, in the same tool or a different one.

<details>
<summary>Watch the memory cycle</summary>

![Illustrative workflow: save a project decision, open a new session, and load the same decision from agent memory.](https://dkh9ehwkisc4.cloudfront.net/static/recolo/files/b1e79955-6dc3-4178-86ec-83448a8ffc97-memory-cycle.gif)

Illustration of the workflow with example records. [Static version](./assets/memory-cycle.png).

</details>

[Learnings and the Inbox](https://docs.recolo.sh/memories/learnings-and-inbox?utm_source=github&utm_medium=readme) explains what gets saved and why.

## Works with

| Tool | Capture | Guide |
| --- | --- | --- |
| Claude Code | Hooks, set up by `recolo setup` | [Claude Code](https://docs.recolo.sh/guides/claude-code) |
| Codex | OpenTelemetry export, set up by `recolo setup` | [Codex](https://docs.recolo.sh/guides/codex) |
| Cursor | Collects Cursor's local sessions, set up by `recolo setup` | [Cursor](https://docs.recolo.sh/guides/cursor) |
| OpenCode | Plugin, set up by `recolo setup` | [OpenCode](https://docs.recolo.sh/guides/opencode) |
| Pi | Extension, installed by `recolo setup` | [Pi](https://docs.recolo.sh/guides/pi) |
| GitHub Copilot CLI | Set up capture and the Recolo skill with `recolo setup --target copilot` | [Copilot](https://docs.recolo.sh/guides/copilot) |
| Antigravity | Collects Antigravity's local sessions, set up by `recolo setup` | [Antigravity](https://docs.recolo.sh/guides/antigravity) |

## Use it from anywhere

**From the terminal**

```bash
recolo agents load web-app                     # what the agent knows
recolo memory search "retry policy"            # search memory
recolo inbox                                   # review pending learnings
recolo agents remember web-app \
  "Keep retries outside the request handler." \
  --long-term --section decisions              # save something by hand
```

**Over MCP.** Any MCP client can use Recolo's 24 tools at `https://api.recolo.sh/mcp`. `recolo mcp install` adds it to Claude Code, Codex, OpenCode, and Antigravity. [MCP setup](https://docs.recolo.sh/mcp) · [Config examples](./examples/mcp/README.md)

**Over HTTP.** Build Recolo into your own agent with the REST API. [API reference](https://docs.recolo.sh/api-reference/overview) · [Shell quickstart](./examples/api/README.md)

**In scripts and CI.** Every command takes `--json`. Use a console API key in `RECOLO_API_KEY`. [CI example](./examples/ci/recolo.yml)

## Plans

Recolo is free to start: the Free plan includes 2 agents, 1 workspace, and 5 MB of storage. Pro and Team raise those limits. [Compare plans](https://docs.recolo.sh/plans?utm_source=github&utm_medium=readme).

## Data and privacy

- Memory, knowledge, and captured sessions are stored in your Recolo workspace. You can turn capture off per tool, for example `recolo claude capture disable`. Each tool's guide shows how.
- When you extract learnings, the session's prompts and replies are sent to a third-party model with secrets redacted first.
- The CLI reports command names, timing, and outcomes, and device registration includes configured Git email addresses. [Command telemetry](./docs/data-controls.md#command-telemetry)

[Data and capture controls](./docs/data-controls.md) · [Privacy](https://recolo.sh/privacy/) · [Security](https://recolo.sh/security/)

## Help and feedback

- Run `recolo doctor` first. It checks your configuration, key, connection, and every installed tool.
- Run `recolo bug` to open a prefilled bug report with your version and platform, then add the `recolo doctor` output. You can also [open an issue](https://github.com/RecoloLabs/recolo/issues/new/choose) directly.
- Report security issues privately: [SECURITY.md](./SECURITY.md).
- [Contributing](./CONTRIBUTING.md): examples, documentation fixes, and reproducible reports are welcome.

## License

This repository holds Recolo's installers, documentation, examples, skills, and issue tracker. The CLI itself is proprietary. [License](./LICENSE.md).
