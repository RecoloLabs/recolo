# Recolo

Give AI agents persistent memory. Keep project decisions, identity, and knowledge available when you start the next session, even when you switch coding tools.

[Sign up](https://console.recolo.sh/auth/signup) · [Get started](#get-started) · [Documentation](https://recolo.sh/docs) · [Examples](./examples/README.md) · [Changelog](./CHANGELOG.md)

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/hero-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="./assets/hero-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
  <img src="./assets/hero-light.svg" alt="Recolo saves the decision to keep retries outside the request handler. A later session loads the same agent and reads that decision from memory.md." width="1280">
</picture>

Recolo stores agent context in a shared workspace. Load it from the terminal, save useful decisions, and search memory before the next task.

Works with **Claude Code, Codex, Cursor, OpenCode, and Pi**, with session capture integrations for GitHub Copilot and Antigravity too.

## Get started

### 1. Sign up and get an API key

[Create a Recolo account](https://console.recolo.sh/auth/signup), open your workspace, then go to **Settings → API keys → Create key**. Choose **write** for this walkthrough, which creates an agent and saves memory. Copy the key when it appears.

### 2. Install and connect

<!-- recolo:install:start -->
The first public CLI release is being prepared. Downloads are not available yet. Installation commands will appear here when the first release is verified.
<!-- recolo:install:end -->

Once the CLI is installed, connect your workspace:

```bash
recolo config init
recolo status
```

Paste your API key into the hidden prompt. `recolo status` confirms the workspace and access level. Your key stays out of shell history.

### 3. Save a decision and load it again

```bash
recolo agents create recall-worker --purpose "Build delivery workers"

recolo agents remember recall-worker \
  "Keep retries outside the request handler." \
  --long-term --section decisions --origin owner

recolo agents load recall-worker
recolo search "request handler" --limit 5
```

The decision is now in the agent's long-term memory. Loading the same agent in a later session returns its identity and memory, including that decision.

[Continue the walkthrough](./docs/getting-started.md) for coding-tool setup and verification.

<details>
<summary>Watch the memory cycle</summary>

![Illustrative workflow: save a project decision, open a new session, and load the same decision from agent memory.](https://dkh9ehwkisc4.cloudfront.net/static/recolo/files/b1e79955-6dc3-4178-86ec-83448a8ffc97-memory-cycle.gif)

Example records, not a terminal recording. [Static version](./assets/memory-cycle.png).

</details>

## Bring memory into your coding tool

Install the bundled Recolo skill for the tool you use:

```bash
recolo skills install recolo --target claude
```

Use `codex`, `cursor`, `opencode`, or `pi` in place of `claude`. Restart or reload the tool, then ask it:

```text
Load the Recolo agent recall-worker. Search its memory before continuing
the delivery worker, and save useful decisions for the next session.
```

The skill teaches the tool how to load, search, and save context through the CLI. You choose when to use it. [Read the skill](./skills/recolo/SKILL.md).

## See what happened

Session capture records prompts, tool calls, and results for review. Preview setup, then launch:

```bash
recolo claude --dry-run
recolo claude --capture-agent recall-worker
```

Capture setup installs persistent hooks, which can also record ordinary sessions using that configuration. Stop forwarding with:

```bash
recolo claude capture disable
```

Use `--no-capture` to skip a launch. Capturing a session and saving memory are separate operations. [Capture controls](./docs/usage.md#session-capture).

Open the terminal workspace to browse sessions and memory:

```bash
recolo ui
```

## More ways to use Recolo

| Task | Start here |
| --- | --- |
| Keep an agent's identity and decisions across sessions | [First memory walkthrough](./docs/getting-started.md) |
| Share project knowledge with your agents | [Commands and workspace scope](./docs/usage.md) |
| Work from a script or CI | [JSON output](./docs/usage.md#scripts-and-ci) · [CI example](./examples/ci/recolo.yml) |
| Use the API directly | [HTTP quickstart](./examples/api/README.md) |
| Configure a coding tool | [Skills](./skills/README.md) · [Capture](./examples/capture/README.md) |
| Change install location, version, or platform | [Installation guide](./docs/installation.md) |

## Help shape Recolo

Found a bug or a missing workflow? [Open an issue](https://github.com/recolohq/recolo/issues/new/choose). Include your CLI version, platform, and `recolo doctor` output. Capture reports also need the coding tool and its version.

Examples, documentation fixes, and reproducible reports are welcome. [Contribution guide](./CONTRIBUTING.md). If Recolo is useful to your work, star this repository so you can find it again.

For security issues, use [private reporting](./SECURITY.md).

## Data and license

Agent memory and enabled session captures are stored in your Recolo workspace. Command telemetry includes the command path, duration, and exit code, but not arguments. Set `RECOLO_DISABLE_TELEMETRY=1` to disable it on a machine. [Data and capture controls](./docs/data-controls.md).

This is the public home for Recolo's CLI downloads, documentation, examples, and issue tracker. The CLI is proprietary and its product source is not published here. [License](./LICENSE.md).
