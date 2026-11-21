# Capture hooks

What `recolo claude` writes into `~/.claude/settings.json` to forward a Claude Code session to Recolo — see [`claude-settings-hooks.json`](./claude-settings-hooks.json).

Every hook runs the same binary with one argument, the event name. The events carry the whole story: a session starts at `SessionStart`, the prompt lands at `UserPromptSubmit`, and `Stop`, `SubagentStop`, and `PreCompact` deliver turns, subagent activity, and the transcript before it compacts. Hooks are `async`, so the harness never waits on Recolo.

Do not hand-edit these entries — run `recolo claude` again after moving the binary. Its edits are marked (the `recolo` word in each command) so your other hooks survive updates. Other harnesses follow the same pattern, each with its own command form (`recolo codex`, `recolo cursor`, `recolo opencode`, `recolo copilot`, `recolo antigravity`, `recolo pi`).

To see the exact plan for this machine before anything is written:

```bash
recolo claude --dry-run
```

To stop forwarding:

```bash
recolo claude capture disable
```
