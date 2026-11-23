# Your first persistent agent

This walkthrough saves one project decision, loads it again, and makes the same context available to a coding tool. `recall-worker` and the delivery-worker decision are examples; use a different agent name if it already exists in your workspace.

## Create an account and API key

1. [Sign up for Recolo](https://console.recolo.sh/auth/signup).
2. Open your workspace and go to **Settings → API keys**.
3. Choose **Create key**, name it, and select **write** for this walkthrough.
4. Copy the key when it appears. The console shows it once.

Creating agents and recording memory need write access. Use a read key for inspection and a capture key for a dedicated session forwarder.

## Install and connect

Check the [current download availability](../README.md#2-install-and-connect), then follow the [installation guide](./installation.md).

```bash
recolo --version
recolo config init
recolo status
```

`config init` asks for the key through a hidden prompt. `status` should show the workspace you intended to use and its access level. Resolve a wrong workspace before saving anything.

## Create an agent

```bash
recolo agents create recall-worker --purpose "Build delivery workers"
```

An agent has identity, voice, operating rules, user preferences, memory, and knowledge. You can inspect its files:

```bash
recolo agents files recall-worker
```

## Save a project decision

```bash
recolo agents remember recall-worker \
  "Keep retries outside the request handler." \
  --long-term --section decisions --origin owner
```

This writes a long-term decision. Omit `--long-term` for a dated daily-log entry. Use `--origin owner` for something you said, `agent` for the assistant's conclusion, and `untrusted` for material copied from another source. Keep untrusted material in daily logs or knowledge documents.

## Verify the memory

```bash
recolo agents load recall-worker
recolo search "request handler" --limit 5
```

The load includes the agent's identity and long-term memory. Find the retry decision in the returned memory. Search should return that statement with its agent and source location. Check the hit's agent before using it: search spans the workspace's agent files.

Run `recolo agents load recall-worker` in another terminal session. The saved decision should still be there. Loading returns context; saving memory is an explicit operation.

## Use it with a coding tool

```bash
recolo skills install recolo --target claude
```

Choose `codex`, `cursor`, `opencode`, or `pi` for another supported tool. Restart or reload it after installation. Keep `recolo` on the tool's PATH, then ask:

```text
Load the Recolo agent recall-worker. Search its memory before continuing
the delivery worker, and save useful decisions for the next session.
```

Check that the tool loads the intended agent and finds the retry decision. The skill uses the CLI to load context on request and recall relevant material as the task needs it. Skill installation does not enable session capture.

## Review a captured session

Capture is optional. First inspect what setup would change:

```bash
recolo claude --dry-run
```

Then launch with explicit agent attribution:

```bash
recolo claude --capture-agent recall-worker
```

This installs persistent capture hooks for that configuration, which may also capture ordinary Claude Code launches. After a session, inspect it with:

```bash
recolo conversations list --agent recall-worker
recolo ui
```

Stop future forwarding with `recolo claude capture disable`. Use `--no-capture` to skip one Recolo-managed launch. [Data controls](./data-controls.md) explain the scope.

## If something fails

| Symptom | Next step |
| --- | --- |
| `recolo` is not found | Follow the installer's PATH instruction, then open a new terminal. |
| Connection or authentication fails | Run `recolo status`. Confirm the workspace, key, and selected context. |
| Reads work but a write fails | Check that this walkthrough's key has write access. |
| The coding tool cannot find Recolo | Check its PATH, install the skill for that tool, and restart or reload it. |
| A session is missing | Run `recolo doctor` and the tool's `capture status` command. |

For a reproducible problem, [file an issue](https://github.com/recolohq/recolo/issues/new/choose) with your version, platform, and diagnostics. Remove private resource names before posting diagnostics publicly.
