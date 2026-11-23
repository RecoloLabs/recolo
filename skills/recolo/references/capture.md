# Capture and transcripts

Memory operations do not require capture. `recolo claude` configures persistent
Claude hooks and installs the skill before launching. Those hooks also apply
to ordinary Claude sessions using the same configuration. `recolo pi` installs
and updates the bundled Pi extension and skill. Use `--capture-agent NAME` on a launcher
to attribute capture; load the agent's context separately with `agents load`.

Capture forwards messages, tool calls, provider requests, and token usage.
There is no secret scanning or masking. Inspect the destination and capture
status before configuring it; do not enable it just to read or save memory.

```sh
recolo claude check
recolo claude capture status
recolo claude --no-capture            # skip this run; works offline
recolo claude capture disable        # persistently stop forwarding
recolo claude capture enable
recolo claude capture uninstall      # remove Recolo hooks
recolo pi --no-capture
recolo pi capture disable
recolo pi capture uninstall
recolo opencode --no-capture
recolo opencode capture status
recolo opencode sync --session <id> --print   # map one session, write nothing
recolo cursor sync --session <id> --print
recolo cursor hooks install                   # optional; capture works without it
recolo copilot sync --session <id> --print
recolo copilot otel enable                    # optional supplementary telemetry
recolo antigravity sync --session <id> --print
recolo antigravity hooks install              # optional
```

Cursor, GitHub Copilot CLI and Antigravity are read from the stores those tools
already keep, so `recolo endpoint collect` captures them with no launcher and no
hooks. Their hooks only lower latency; a missed hook is repaired by the next
sweep. Copilot telemetry is supplementary and opt-in, and Antigravity reports an
unrecognized transcript schema instead of guessing at its records.

`--no-capture` skips setup and forwarding for one launch; it does not remove
installed hooks. Persistent disable is honored by hooks/extensions; uninstall
preserves unrelated hooks and custom files. `RECOLO_FORWARD=off` also disables
forwarding. Capture failures are logged rather than interrupting the session.

```sh
recolo conversations list --agent <name> --has errors --days 7
recolo conversations list --agent <name> --search "deploy"
recolo conversations get <id> --category command --severity high --search "pytest"
recolo conversations follow <id> --once
recolo conversations export <id> --format markdown --output transcript.md
recolo conversations import --source codex --file history.jsonl --dry-run
recolo pi capture diagnostics
recolo claude capture diagnostics
```

List search covers session IDs and prompts, not every message. Get searches
events inside a selected session. Follow and export use ingestion sequence
order; imported timestamps can be out of order. Import retries use stable
dedupe keys. Diagnostics report batch acknowledgment/failure for the selected
credential without storing transcript content. Importing history does not enable
live capture. Use the selected tool's capture status to inspect its integration.
