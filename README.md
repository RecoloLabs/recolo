<h1 align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/RecoloLabs/recolo/cb16741c5c5e5c4db88bcd1fc96dadd5ec099b15/assets/recolo-footer-trace-mobile.svg">
    <img src="https://raw.githubusercontent.com/RecoloLabs/recolo/cb16741c5c5e5c4db88bcd1fc96dadd5ec099b15/assets/recolo-footer-trace.svg" alt="Recolo. Self-improving memory for coding agents." width="960">
  </picture>
</h1>

<h2 align="center">Recolo turns your coding sessions into a self-improving memory your next session can use.</h2>

<p align="center">Connect the tools you already use. Recolo works with Claude Code, Codex, Cursor, GitHub Copilot CLI, Antigravity, OpenCode, Pi, and Command Code.</p>

<p align="center">
  <a href="https://github.com/RecoloLabs/recolo/releases/latest"><img src="https://img.shields.io/github/v/release/RecoloLabs/recolo?style=flat-square&amp;color=006A4E" alt="Latest Recolo release"></a>
  <a href="https://www.npmjs.com/package/@recolo/recolo"><img src="https://img.shields.io/badge/npm-%40recolo%2Frecolo-006A4E?style=flat-square" alt="Install Recolo with npm"></a>
  <a href="https://github.com/RecoloLabs/homebrew-tap"><img src="https://img.shields.io/badge/Homebrew-recolo-006A4E?style=flat-square" alt="Install Recolo with Homebrew"></a>
  <a href="https://docs.recolo.sh/"><img src="https://img.shields.io/badge/docs-docs.recolo.sh-006A4E?style=flat-square" alt="Recolo documentation"></a>
  <a href="https://docs.recolo.sh/installation"><img src="https://img.shields.io/badge/platforms-macOS%20%7C%20Linux%20%7C%20Windows-006A4E?style=flat-square" alt="Recolo runs on macOS, Linux, and Windows"></a>
  <a href="https://github.com/RecoloLabs/recolo/actions/workflows/ci.yml"><img src="https://github.com/RecoloLabs/recolo/actions/workflows/ci.yml/badge.svg?branch=main" alt="Public repository checks"></a>
</p>

<p align="center">
  <strong><a href="#install">Install Recolo</a></strong> ·
  <a href="#features">Features</a> ·
  <a href="#work-with-your-assistant">Workflows</a> ·
  <a href="https://docs.recolo.sh/">Docs</a> ·
  <a href="./CHANGELOG.md">Changelog</a>
</p>

## What is Recolo?

Recolo gives your coding assistant a memory of your work. Save project decisions, preferences, and findings in your workspace, then pick up with that context in a fresh session in Claude Code, Codex, Cursor, or another connected tool.

A project can involve hundreds of conversations over months, and you may use several tools along the way. What you learn in one of those conversations should help with the others.

Read the full product release: [Introducing Recolo](https://recolo.sh/blog/introducing-recolo/)

## What did we achieve last week?

Ask your assistant for a weekly recap using the Recolo skill or Recolo MCP. Both can pull an activity report across your connected coding tools and open the source sessions for details.

```text
What did we achieve last week across all my AI agents? Group completed work by project, list open follow-ups, and link to the source sessions.
```

**Example recap**

> **Billing service**
>
> - Added CSV invoice exports with date filters and regression tests. *Codex · Invoice export*
> - **Open:** Confirm how export dates should display across time zones.
>
> **Database migration**
>
> - Ran the customer schema migration in staging and verified the backfill counts. *Claude Code · Staging rehearsal*
> - **Open:** Schedule the production cutover.

Open a source session to see the activity behind the recap. [Review work activity](https://docs.recolo.sh/memories/activity)

<p><img src="./assets/console/session-activity-dark.webp" width="840" alt="A captured coding session with an activity timeline and flagged tool calls."></p>

## Features

- **Pick up across tools** with the same agent profile, saved decisions, and recent notes.
- **Learn from a session** with **Extract learnings**, then review suggested decisions, preferences, and lessons in the [Inbox](https://docs.recolo.sh/memories/learnings-and-inbox).
- **Find earlier work** by [searching sessions](https://docs.recolo.sh/memories/search) for a decision, debugging trail, or file change. [Resume a session](https://docs.recolo.sh/cli/sessions#resume) when you want to keep working in the original tool.
- **Turn rough notes into project context** by organizing [plain text](https://docs.recolo.sh/agents/importing) into saved decisions, follow-ups, and reference docs.
- **Share project context** by giving agents on the same codebase access to its [decisions and runbooks](https://docs.recolo.sh/projects).
- **See what shipped across your agents** with [work activity](https://docs.recolo.sh/memories/activity) for a week, a month, or a period you choose.
- **Pick up unfinished work** by bringing [open todos](https://docs.recolo.sh/memories/todos) and their notes into your next session.
- **See how models handled a project** by checking the models used, recorded token usage, and results in [past sessions](https://docs.recolo.sh/memories/search).
- **Keep decisions current** by editing a saved memory and checking its [version history](https://docs.recolo.sh/memories/overview#versions-and-history).
- **Use Recolo in your own tools** through the [CLI](https://docs.recolo.sh/cli/overview), [MCP](https://docs.recolo.sh/mcp), or [API](https://docs.recolo.sh/api-reference/overview).

## Install

**Ask your assistant**

```text
Read https://recolo.sh/start.md then set me up on Recolo.
```

**Install with npm**

With Node.js 18 or later, run this on macOS, Linux, or Windows. The first run downloads and verifies the matching CLI release.

```bash
npm i -g @recolo/recolo
```

### Install with Homebrew

Install or update Recolo on macOS or Linux through the [Recolo Homebrew tap](https://github.com/RecoloLabs/homebrew-tap).

```bash
brew install recololabs/tap/recolo
```

If Recolo is already installed through the tap, run `brew upgrade recololabs/tap/recolo`.

### Install with a script

<!-- recolo:install:start -->
**macOS and Linux**

```bash
curl -fsSL https://recolo.sh/install.sh | bash
```

**Windows PowerShell**

```powershell
powershell -c "irm https://recolo.sh/install.ps1 | iex"
```

The installers check the archive when the release checksum is available. [Manual downloads](https://github.com/RecoloLabs/recolo/releases/latest) · [Other installation options](./docs/installation.md)
<!-- recolo:install:end -->

## Start in two minutes

```bash
recolo
```

Sign in or create an account in your browser. Back in the terminal, review the tools Recolo detected and choose which ones to connect.

## Work with your assistant

### Search across a workspace

Ask your assistant to find a decision when you remember what it was about but aren’t sure which agent saved it.

```text
Find what we decided about how to name exported invoice files. Search workspace and billing project memory, then link the decision and any open follow-ups.
```

[Search memory](https://docs.recolo.sh/memories/search) across agents, projects, and workspace entries. Open a match to see where it belongs and follow the source when one is available.

<p><img src="./assets/console/workspace-memory-dark.webp" width="840" alt="Workspace memory in the Console showing entries from multiple agents and projects."></p>

### Which models worked best on the migration?

Before you pick a model for the next task, see how the models you already used handled similar work.

```text
Which models did we use in the migration project, and which worked best for each kind of task? Compare similar tasks by what got finished, time, and token use where available. Link to the source sessions and flag where the evidence is thin.
```

Look at planning, code changes, and debugging separately. Your assistant can use captured sessions to explain which comparisons hold up. [Search past sessions](https://docs.recolo.sh/memories/search)

### Pick up the migration after the weekend

Ask your assistant to pull together what’s still open and what would move it forward.

```text
Load the Recolo agent for our migration project. What's still open? Find the cutover rehearsal notes and tell me what would unblock the next task.
```

Follow the notes back to the decision or session that left the work open. [Pick up open work](https://docs.recolo.sh/memories/todos#picking-up-open-work)

### Carry a decision into a new session

Open a connected coding tool and ask your assistant to save a decision for a sample project.

```text
Create a Recolo agent called billing-service to help me plan new features, make code changes, and track project decisions.

Remember that we're using our existing packages for new billing features. Adding a package requires a security review.
```

Open a new session in the same tool or another connected tool.

```text
Load the Recolo agent billing-service.

We're planning an invoice export feature. What should I keep in mind when choosing dependencies?
```

> **Saved decision**
>
> We're using our existing packages for new billing features. Adding a package requires a security review.

Look for a plan that uses the existing packages. [Quickstart](https://docs.recolo.sh/getting-started)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://recolo.sh/static/img/console/agent-stats-dark.webp">
  <img src="https://recolo.sh/static/img/console/agent-stats-light.webp" width="788" height="290" alt="A Recolo agent with 3,908 memory entries and 24 knowledge documents.">
</picture>

### Turn kickoff notes into a project handoff

Paste your kickoff notes into your assistant. A dependency decision can go into memory, while the staging checklist stays available as a document the next session can pull up.

```text
Organize these notes for my billing-service agent in Recolo. Group related notes, pull out decisions and open questions, and suggest what belongs in knowledge. Show me the draft before saving.
```

Once the draft looks right, tell your assistant what to save. [Import notes and memories](https://docs.recolo.sh/agents/importing)

### Give a new assistant the deployment runbook

When another agent takes over a rollout, it can find the same runbook in the project’s knowledge.

```text
Load the Recolo agent web-backend. Find the web project's deploy runbook and tell me what we check before promoting staging. Link the document.
```

Use **History** on the runbook to compare revisions or restore the last reviewed version. [Share project context](https://docs.recolo.sh/guides/team-shared-context#verify) · [Restore a document version](https://docs.recolo.sh/knowledge#edit-versions-and-restore)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://recolo.sh/static/img/console/agent-knowledge-dark.webp">
  <img src="https://recolo.sh/static/img/console/agent-knowledge-light.webp" alt="Reference documents in the agent’s Knowledge tab, with version and usage information.">
</picture>

### Find the fix from last time

When a staging deploy fails again, ask your assistant to find the earlier investigation.

```text
Have we seen this staging deploy failure before? Find the session where we resolved it and show me what worked.
```

Open the source session to see the command, file change, or decision that resolved it. [Search memory and sessions](https://docs.recolo.sh/memories/search)

For a second example, [see how an assistant finds the fix for a headless browser left running after a failed test](https://recolo.sh/how-it-works/).

If the investigation is still open, run `recolo resume SESSION_ID` on a machine that has the original coding tool and its local session history. [Resume a session](https://docs.recolo.sh/cli/sessions#resume)

### Trace a migration change before rollout

```text
Find the migration session that updated the customer schema. What changed, which checks failed, and what did we do about them? Link to the source session.
```

Use the activity timeline to find the busy part of the run, then open a flagged event to see the turn where it occurred. One sample session ran for 8 hours and 9 minutes and recorded 1,423 events, including 332 tool calls. [View your sessions](https://docs.recolo.sh/session-capturing#view-your-sessions)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://recolo.sh/static/img/console/session-details-dark.webp">
  <img src="https://recolo.sh/static/img/console/session-details-light.webp" width="496" height="818" alt="A session’s recorded duration, events, tool calls, and flagged events.">
</picture>

### Decide what your agents should remember

After extracting learnings from your sessions, ask your assistant to group the suggestions and surface the ones that will matter on the next release.

```text
Review the Inbox suggestions for billing-service. Group related items and suggest which decisions to keep for future releases.
```

Keep the invoice rounding decision in billing project memory so agents working on that codebase can find it. When you reject a suggestion, a reason such as “one-off workaround” can help guide later suggestions. [Review what your agents learned](https://docs.recolo.sh/guides/review-what-agents-learned)

<p><img src="./assets/console/inbox-pending-dark.webp" width="840" alt="The Console Inbox listing pending learnings and other suggestions from captured sessions."></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://recolo.sh/static/img/console/hero-approve-dark.webp">
  <img src="https://recolo.sh/static/img/console/hero-approve-light.webp" alt="A suggested learning open in the Recolo Inbox with Approve and Reject controls.">
</picture>

### Update a decision when a policy changes

```text
Update the reviewer agent's release checklist memory to require two approvals and green CI. Show me what changed.
```

Long-term memory keeps previous versions you can compare and restore. When a finding came from a session, its source link lets you revisit the original discussion. Set a re-check date for a temporary decision, such as a model version you pinned for the migration. [Memory history and re-checks](https://docs.recolo.sh/memories/overview#versions-and-history)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://recolo.sh/static/img/console/agent-memory-dark.webp">
  <img src="https://recolo.sh/static/img/console/agent-memory-light.webp" alt="Long-term memory entries with edit and history controls in Recolo.">
</picture>

### Share a session

Ask your assistant to find the session you want to share.

```text
Find the session where we agreed to run a preview deployment before merging web changes, and give me its session ID.
```

Open it in the Console and choose **Session actions › Share session**. Set an expiry, choose **Create link**, then **Copy link**. [Share a session](https://docs.recolo.sh/guides/share-a-session#share-a-captured-session)

When a reviewer needs a particular revision of a workspace runbook, pin the share link to that version. [Share a workspace file](https://docs.recolo.sh/guides/share-a-session#share-a-workspace-file)

## How it works

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/hero-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="./assets/hero-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg">
  <img src="./assets/hero-light.svg" alt="A coding assistant uses a decision saved in an earlier session." width="1280">
</picture>

1. **Capture:** Sessions from the tools you set up appear in your workspace.
2. **Learn:** When a session has something worth keeping, open it in the [Console](https://console.recolo.sh/?utm_source=github&utm_medium=readme) and choose **Extract learnings**. Recolo can save clear, important findings to memory. Suggestions that need a decision appear in the **Inbox**.
3. **Remember:** Memory is organized into facts, preferences, decisions, open threads, skills, and lessons, with full version history.
4. **Reuse:** When the next session starts, the agent loads that memory, in the same tool or a different one.

### From Claude Code to Codex

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/billing-memory-handoff.png">
  <img src="./assets/billing-memory-handoff.gif" width="900" alt="Claude Code saves a billing dependency decision. In a new Codex session, the assistant recalls it when asked about a CSV export package.">
</picture>

<p><a href="./assets/billing-memory-handoff.png">Still frame</a></p>

[Learnings and the Inbox](https://docs.recolo.sh/memories/learnings-and-inbox?utm_source=github&utm_medium=readme) explains what gets saved and why.

<p><img src="./assets/console/memory-log-days-dark.webp" width="840" alt="The Delivery API agent’s daily log with a saved decision and a note from November 15."></p>

## Works with

Run `recolo setup` and choose the coding tools you want to connect. Each guide shows how to check capture and use Recolo with that tool.

| Tool | Guide |
| --- | --- |
| Claude Code | [Claude Code](https://docs.recolo.sh/guides/claude-code) |
| Codex | [Codex](https://docs.recolo.sh/guides/codex) |
| Cursor | [Cursor](https://docs.recolo.sh/guides/cursor) |
| GitHub Copilot CLI | [Copilot](https://docs.recolo.sh/guides/copilot) |
| OpenCode | [OpenCode](https://docs.recolo.sh/guides/opencode) |
| Pi | [Pi](https://docs.recolo.sh/guides/pi) |
| Antigravity | [Antigravity](https://docs.recolo.sh/guides/antigravity) |
| Command Code | [Command Code](https://docs.recolo.sh/cli/sessions#commandcode) |

See [Supported tools](https://docs.recolo.sh/guides/supported-tools) for what each tool captures and how it connects to Recolo memory.

<p><img src="./assets/console/connected-tools.png" width="840" alt="Pi, Codex, Claude Code, and OpenCode connected to one Recolo workspace."></p>

### Claude Code plugin

```text
/plugin marketplace add RecoloLabs/recolo
/plugin install recolo@recolo
```

The plugin adds the Recolo skill and MCP server. Install the CLI and run `recolo login` to use the skill. Run `recolo setup` to enable session capture. [Claude Code plugin setup](https://docs.recolo.sh/working-with-your-assistant#the-claude-code-plugin)

## Use it from anywhere

**From the terminal**

```bash
recolo agents load billing-service             # what the agent knows
recolo memory search "dependency review"       # search memory
recolo inbox                                   # review pending learnings
recolo agents remember billing-service \
  "Review new billing dependencies for security." \
  --long-term --section decisions              # save something by hand
```

**Over MCP:** Connect an MCP client to `https://api.recolo.sh/mcp` to use Recolo memory. `recolo mcp install` can configure Claude Code, Codex, OpenCode, Antigravity, and Command Code. [MCP setup](https://docs.recolo.sh/mcp) · [Config examples](./examples/mcp/README.md)

**Over HTTP:** Build Recolo into your own agent with the REST API. [API reference](https://docs.recolo.sh/api-reference/overview) · [Shell quickstart](./examples/api/README.md)

**In scripts and CI**, save release notes to project knowledge when a GitHub release ships. Your assistant can pull up those notes the next time it works on the project. Use `--json` for structured output and set `RECOLO_API_KEY` through your CI secret store. [Working in CI pipelines](https://docs.recolo.sh/guides/ci-pipelines) · [Sample GitHub Actions workflow](./examples/ci/recolo.yml)

Load the agent context with a Read key when a review job needs the project’s decisions before it starts.

```bash
recolo agents load billing-service --json > recolo-context.json
```

## Plans

You can start on the Free plan without a payment card. [See current limits](https://docs.recolo.sh/plans?utm_source=github&utm_medium=readme).

## Data and privacy

You control what you capture, share, and delete in your workspace.

Export an agent’s profile, memory, notes, and knowledge as a ZIP to bring a copy into another workspace. [Import a Recolo export](https://docs.recolo.sh/agents/importing-zip)

[Manage your data](https://docs.recolo.sh/settings/data-and-backups) · [Privacy Policy](https://recolo.sh/privacy/)

## Help and feedback

What did you have to explain to your assistant twice? Share the detail you wish it had remembered in [Discussions](https://github.com/RecoloLabs/recolo/discussions).

- Run `recolo check --details` to check your connection, capture setup, and delivery.
- Run `recolo bug` to open a prefilled report with your version and platform, or [open an issue](https://github.com/RecoloLabs/recolo/issues/new/choose). Review diagnostics before attaching them.
- Report security issues privately: [SECURITY.md](./SECURITY.md).
- [Contributing](./CONTRIBUTING.md): examples, documentation fixes, and reproducible reports are welcome.

[Releases](https://github.com/RecoloLabs/recolo/releases) · [Changelog](./CHANGELOG.md) · [Website](https://recolo.sh/)

## License

[Recolo License](./LICENSE.md) · [Terms of Service](https://recolo.sh/terms/)
