<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/recolo-mark-paper-animated.svg">
    <img src="./assets/recolo-mark-ink-animated.svg" alt="The Recolo mark, drawn stroke by stroke" width="160">
  </picture>

  <h1 align="center">Self-Improving Memory for Coding Agents</h1>

  <p>
    <strong>Recolo studies your coding sessions the way a colleague would, and turns what it learns into memory your next session starts with.</strong>
  </p>

  <p>
    A session about a payments API ended with a decision: retries must be idempotent, and every retry carries the original Idempotency-Key, so the gateway refuses a second charge on the same payment intent.<br>
    The agent that worked that out knew why. The agent you open tomorrow does not.<br>
    Recolo closes that gap once, for every tool you use.
  </p>

  <p>
    <a href="./examples/missing-row/README.md"><strong>Try the handoff</strong></a> ·
    <a href="#install">Install</a> ·
    <a href="https://docs.recolo.sh/">Docs</a> ·
    <a href="https://recolo.sh/">Website</a>
  </p>

  <img src="./assets/console/memory-log-days-dark.webp" alt="The Delivery API agent's memory log showing a decision and a note from November 15" width="100%">
</div>

## Overview

Recolo captures your sessions in Claude Code, Codex, Cursor, OpenCode, Pi, GitHub Copilot, and Antigravity, then reads them the way a senior colleague would: what was decided and why, what broke and how it got fixed, what you corrected twice, what is still open.

What comes out:

- **Decisions and patterns**, saved as they happen, each with a link to the session it came from.
- **The Inbox** for anything that needs your judgment. Approve writes it into memory. Reject it with a reason like “one-off workaround” and Recolo proposes fewer of that kind next time.
- **One memory per agent**, loaded by the next session in any connected tool. Mid-session, the Recolo MCP answers a question and shows the source it came from.

## What it looks like

### An agent that learned from 6,120 sessions

The Delivery API agent holds 3,908 memory entries and 24 knowledge documents. Facts carry a version, an importance score, and their history, so anything can be reverted.

<img src="./assets/console/agent-memory-dark.webp" alt="The Delivery API agent's memory: 3,908 entries, including the fact that checkout charges carry an Idempotency-Key generated at the request edge, with version, importance, and history per entry" width="100%">

### The Inbox: you decide what deserves to stay

One workspace, one week of normal work: 48 proposals waiting, 33 of them memory, the rest risks, todos, and skills. Nothing enters memory without a yes or a no.

<img src="./assets/console/inbox-pending-dark.webp" alt="The Recolo Inbox with 48 pending proposals, including the payment-retries-must-be-idempotent memory at 92 percent with its source session" width="100%">

<img src="./assets/console/hero-approve-dark.webp" alt="Approving a proposal writes it into memory; the reject control takes an optional reason" width="100%">

### Session forensics

Sessions are kept in full. This run: 8 hours 9 minutes, 1,423 events, 332 tool calls. Activity per hour, every tool call in order, and flagged events that link to the turn where they happened, so you see the error before you re-run the command.

<table>
  <tr>
    <td width="72%"><img src="./assets/console/session-activity-dark.webp" alt="Session activity: events per hour across a nine-hour run, filterable by severity" width="100%"></td>
    <td width="28%"><img src="./assets/console/session-details-dark.webp" alt="Session details: 8 hours 9 minutes, 1,423 events, 332 tool calls" width="100%"></td>
  </tr>
</table>

### One workspace, one memory

Everything the workspace remembers, whichever agent or project it belongs to: 24,816 entries. The payments open thread and the delivery decision live in the same searchable place.

<img src="./assets/console/workspace-memory-dark.webp" alt="Workspace memory: 24,816 entries across workspace, projects, and agents, including the duplicate-charge open thread for payments-api" width="100%">

### It plugs into the tools you already run

On first run, `recolo` finds your tools and asks before enabling capture. Four harnesses in the sample workspace, 604 sessions captured.

<img src="./assets/console/connected-tools.png" alt="The harnesses table: Pi, Codex, Claude Code, and OpenCode connected to one workspace with 251, 70, 91, and 192 captured sessions" width="100%">

## Install

<!-- recolo:install:start -->
**macOS and Linux**

```bash
curl -fsSL https://recolo.sh/install.sh | bash
```

**Windows PowerShell**

```powershell
irm https://recolo.sh/install.ps1 | iex
```

See the [installation guide](./docs/installation.md) for version selection, PATH setup, and updates.
<!-- recolo:install:end -->

Then connect your coding tools:

```sh
recolo
```

Setup opens the browser if you need to sign in or create an account. Connect this machine to your workspace, then return to the terminal to review and enable capture for the detected tools. For the handoff, enable **Extract learnings** in your sample workspace under **Settings › Policies**. The walkthrough includes both prompts and how to find the original session. [Try the handoff](./examples/missing-row/README.md#connect-the-two-sessions)

## What a handoff looks like

- **The missing row.** Find the export bug in Claude Code. A fresh Codex session writes the regression test with the row count withheld from the prompt, because the finding is already in memory. [Watch the demo](./assets/missing-row.gif) · [Run the walkthrough](./examples/missing-row/README.md)
- **Billing retries.** Claude Code learns why new packages need a security review, so Codex puts failed charges back on the existing queue without asking. [Try the billing walkthrough](./docs/getting-started.md)
- **Headless browser tests.** Claude Code searches earlier sessions and finds the fix for a browser left running after a failed test. [See the MCP walkthrough](https://recolo.sh/how-it-works/)

## Connect your tools

[Claude Code](https://docs.recolo.sh/guides/claude-code) · [Codex](https://docs.recolo.sh/guides/codex) · [Cursor](https://docs.recolo.sh/guides/cursor) · [OpenCode](https://docs.recolo.sh/guides/opencode) · [Pi](https://docs.recolo.sh/guides/pi) · [GitHub Copilot CLI](https://docs.recolo.sh/guides/copilot) · [Antigravity](https://docs.recolo.sh/guides/antigravity)

Claude Code also supports the Recolo plugin. In Claude Code, run:

```text
/plugin marketplace add RecoloLabs/recolo
/plugin install recolo@recolo
```

For custom tools and automation, see the [MCP examples](./examples/mcp/README.md), [HTTP quickstart](./examples/api/README.md), and [CI workflow](./examples/ci/recolo.yml).

## Feedback and releases

What did you have to explain to your coding agent twice? Share the detail you wish it had remembered in [Discussions](https://github.com/RecoloLabs/recolo/discussions). Workflow examples and docs fixes are welcome. [Contributing](./CONTRIBUTING.md)

For setup issues, run `recolo check --details`. Review the diagnostics for private details before using `recolo bug` or [filing an issue](https://github.com/RecoloLabs/recolo/issues/new/choose). Report vulnerabilities through the [security policy](./SECURITY.md).

[Releases](https://github.com/RecoloLabs/recolo/releases) · [Changelog](./CHANGELOG.md) · [Website](https://recolo.sh/) · [Privacy](https://recolo.sh/privacy/)

The Recolo CLI is proprietary. [License](./LICENSE.md)
