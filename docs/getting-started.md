# Get started

This takes about five minutes: install the CLI, sign in, connect your coding tool, and watch Recolo carry what one session learned into the next.

## 1. Install

```bash
curl -fsSL https://recolo.sh/install.sh | bash
```

Windows: `irm https://recolo.sh/install.ps1 | iex`. Other options are in the [installation guide](./installation.md).

## 2. Sign in

```bash
recolo login
```

Your browser opens the Recolo console. Sign in, or create a free account, and approve the machine. The CLI saves a session key that lasts seven days. `recolo status` shows the workspace you are connected to.

## 3. Connect your coding tools

```bash
recolo setup
```

Setup finds the coding tools installed on this machine (Claude Code, Codex, Cursor, OpenCode, Pi, Antigravity), shows a plan, and asks before it writes anything. It installs the Recolo skill and wires session capture for each tool you approve. Use `recolo setup --dry-run` to see the plan only.

To give a tool direct access to Recolo through MCP as well:

```bash
recolo mcp install
```

## 4. Work as usual, then let Recolo learn

Open your coding tool and work normally. Captured sessions appear under **Sessions** in the [console](https://console.recolo.sh). Open one and choose **Extract learnings**. Recolo files what the session taught: clear, important items go straight to memory, and the rest wait in the **Inbox** for you to approve or reject.

## 5. Start the next session with that memory

The Recolo skill loads memory when your tool starts work. You can check what an agent will receive yourself:

```bash
recolo agents list
recolo agents load <agent-name>
recolo memory search "retry policy"
```

## Save something by hand

You can also write memory directly, from a script or the terminal:

```bash
recolo agents create recall-worker --purpose "Build delivery workers"
recolo agents remember recall-worker \
  "Keep retries outside the request handler." \
  --long-term --section decisions --origin owner
recolo agents load recall-worker
```

## Next steps

- [How capture works for each tool](https://docs.recolo.sh/session-capturing)
- [Learnings and the Inbox](https://docs.recolo.sh/memories/learnings-and-inbox)
- [MCP setup](https://docs.recolo.sh/mcp)
- [CLI reference](https://docs.recolo.sh/cli/overview)

Something not working? Run `recolo doctor` and see [common issues](https://docs.recolo.sh/support/common-issues).
