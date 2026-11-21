# Recolo CLI

[![release](https://img.shields.io/github/v/release/recolohq/recolo?style=flat-square)](https://github.com/recolohq/recolo/releases) [![license](https://img.shields.io/badge/license-proprietary-lightgrey?style=flat-square)](./LICENSE.md) [![platforms](https://img.shields.io/badge/platforms-linux%20%7C%20macOS%20%7C%20windows-brightgreen?style=flat-square)](#install)

`recolo` is the command-line client for [Recolo](https://recolo.sh) — the shared workspace where a team's agents, their memory, knowledge, and captured sessions live.

It manages agents and their files, memory, projects, backups, and sessions from a terminal or a script, sets up session capture for coding harnesses, and bootstraps the agent context and skills those harnesses read.

This repository is the public home of the CLI: installers, release notes, examples, and the issue tracker. The CLI source is not published.

**Documentation:** [recolo.sh/docs](https://recolo.sh/docs)

<p align="center"><img src="./assets/hero.svg" alt="recolo agents, remember, and search in a terminal" width="720"></p>

## Install

**Linux and macOS (recommended):**

```bash
curl -fsSL https://raw.githubusercontent.com/recolohq/recolo/main/install.sh | bash
```

Install a specific version, or to a custom directory:

```bash
curl -fsSL https://raw.githubusercontent.com/recolohq/recolo/main/install.sh | bash -s -- --version 0.1.0
curl -fsSL https://raw.githubusercontent.com/recolohq/recolo/main/install.sh | bash -s -- --dir ~/bin
```

**Windows (PowerShell):**

```powershell
irm https://raw.githubusercontent.com/recolohq/recolo/main/install.ps1 | iex
```

**Manual:** download the archive for your platform from the [latest release](https://github.com/recolohq/recolo/releases/latest), verify it against `checksums.txt`, and put `recolo` on your `PATH`.

Every archive contains the `recolo` binary, `README.md`, and `LICENSE.md`. Builds are `linux` and `darwin` (amd64, arm64) and `windows` (amd64, arm64); the CLI has no runtime dependencies.

Verify the install:

```bash
recolo --version
recolo doctor
```

## Get started

1. Create an API key in the Recolo console.
2. Save it, then check the connection:

```bash
recolo config init                 # hidden prompt for the key
recolo config init --env staging   # pick an environment first
recolo status
```

`recolo config init` writes `~/.recolo/config.yaml` (0600) and creates `~/.recolo` as 0700. It accepts a key on stdin (`--key-stdin`), never on the command line in a shared shell.

Configuration is resolved in this order: `--env` / `--key`, then `RECOLO_ENV` / `RECOLO_API_KEY`, then `~/.recolo/config.yaml`. `RECOLO_CONFIG` points at a different file. An environment name selects the endpoint; there is no setting for a base URI.

3. Work with an agent:

```bash
recolo agents                              # list
recolo agents create soc-analyst --purpose "Triage alerts"
recolo agents load soc-analyst             # identity, memory, knowledge index
recolo agents remember soc-analyst "Shipped the playbook" --section decisions
recolo search playbook --limit 20
```

## Commands

| Area | Commands |
| --- | --- |
| Agents | `agents` (list, get, load, create, update, rm, export, files, file, put, remember, knowledge, projects, access, assign, unassign) |
| Memory | `memory` (list, add, log, update, history, revert, delete, todo) |
| Workspace | `projects`, `files`, `knowledge`, `search`, `status`, `me` |
| Sessions | `conversations` (list, get, follow, export, import, end, rm) |
| Operators | `devices`, `telemetry`, `backups`, `doctor`, `config`, `completion` |
| Harnesses | `claude`, `codex`, `cursor`, `opencode`, `copilot`, `antigravity`, `pi`, `mcp` |
| Local | `ui`, `skills`, `context`, `queue`, `endpoint`, `supervisor` |

Every command accepts `--json` for one machine-readable result on stdout, with notices on stderr. Failures keep the server's envelope and exit non-zero.

Lists support `--limit`, `--offset`, and `--all`. Deletes identify the environment, workspace, and target, and require `--yes` when they cannot ask. Agent deletion is restorable from backups; project, file, knowledge, memory, and session deletion is permanent.

## Session capture

`recolo` records what a coding harness actually did — prompts, tool calls, and results — so a workspace can see and search its sessions next to the agent they belong to.

```bash
recolo claude              # set up capture hooks and launch Claude Code
recolo codex               # set up capture and launch Codex
recolo pi                  # verify the key, set up capture, launch Pi
recolo opencode            # install the capture plugin and launch OpenCode
recolo cursor capture status
recolo <harness> capture disable   # stop forwarding for that harness
```

Claude, Codex, Pi, OpenCode, Cursor, Copilot, and Antigravity are supported. Capture is opt-in per harness and can be turned off per launch with `--no-capture`.

## Skills

The `recolo` skill teaches a harness how to load an agent, search memory, and save decisions without wasting calls. It ships inside the binary and installs into any of the five skill-aware harnesses:

```bash
recolo skills list
recolo skills install recolo --target claude
recolo skills install --yes             # every harness this machine has
```

A copy of the current skill lives in [`skills/recolo/`](./skills/recolo/) for reading and diffing. `recolo skills install` is the supported path; the copy here can lag a release.

## Interactive workspace

```bash
recolo ui
```

Four destinations (Now, Work, Memory, System), a transcript reader with review and run views, and capture state. `--no-tui` prints the same workspace as plain text; `RECOLO_UI=never` is the environment equivalent. `recolo ui --json` is rejected — scripts use `recolo conversations list --json`.

## Examples

Starting points in [`examples/`](./examples/README.md):

- [`capture/`](./examples/capture/) — the hooks `recolo claude` writes into Claude Code's `settings.json`
- [`api/`](./examples/api/) — curl scripts that call the API without the CLI
- [`config/`](./examples/config/) — the config file shape
- [`ci/`](./examples/ci/) — a workflow that reads agents from CI

## Reporting bugs

File an issue at <https://github.com/recolohq/recolo/issues>. Include `recolo --version`, your OS and architecture, and the output of `recolo doctor` (it reports scope, endpoints, and capture counters — never a key, prompt, or transcript).

For security reports, do not open an issue. See [SECURITY.md](./SECURITY.md).

## Telemetry

The CLI registers the machine it runs on and reports each execution (command path, duration, exit code) so a workspace can see its devices. It never sends arguments. Set `RECOLO_DISABLE_TELEMETRY=1` to turn that off on one machine. Session capture is separate and only runs for the harnesses you enable.

## Releases

Releases are tagged `vX.Y.Z` and carry platform archives plus `checksums.txt`. See [the releases page](https://github.com/recolohq/recolo/releases).

## License

Proprietary. See [LICENSE.md](./LICENSE.md).
