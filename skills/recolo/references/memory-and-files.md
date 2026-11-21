# Memory and file operations

### Todos

```sh
recolo agents remember <name> "Rotate the capture key" --section todo --origin owner \
  --notes "Blocked on the vault migration"
recolo memory list --agent <name> --log --section todo --status open
recolo memory todo <id> --agent <name> --done
recolo memory todo <id> --agent <name> --open
recolo memory todo <id> --agent <name> --notes "New body"
```

A todo starts `open`. Closing it keeps it in its original day's log with a
`done` marker. Read the list for its record ID before updating it.

### Dates, provenance, and metadata

```sh
recolo agents remember <name> "Kickoff call with the customer" --origin owner \
  --date 2026-03-04 --time 14:00
recolo agents remember <name> "Fixed the drift check" --origin agent \
  --metadata '{"ticket": "E-42"}'
recolo memory add "Owner confirmed release approval is required" --agent <name> \
  --section decisions --origin owner --source "Owner confirmation" --verify-after 2027-01-01
```

Dates are `YYYY-MM-DD`, times are `HH:MM`, both UTC. An earlier date without a
time means 00:00; today without a time means now. Future timestamps are refused.
`--date`, `--time`, and `--notes` apply to daily-log entries, not `--long-term`.

`agents remember` accepts a free-form JSON object in `--metadata` for both daily
and long-term entries. The API returns it as `metadata`, or `{}` when empty.
`memory add` supports `--source` and `--verify-after` for curated records. Recheck
an expired review date against its source before relying on the fact again.
Copied runbook or web content belongs in knowledge or an `untrusted` daily log,
not an `owner` long-term entry.

`recolo memory delete ID --agent NAME` deletes the entry and every stored
version. Main memory is append-only: `recolo memory update ID --agent NAME
--text "..."` stores a new version, `recolo memory history ID --agent NAME`
lists them, and `recolo memory revert ID VERSION --agent NAME` writes an old
version as the newest one. Nothing is overwritten. `agents put memory.md` only
adds entries the agent does not already have; it never deletes or edits.

### Knowledge and versioned files

Use an explicit scope for writes; see the scope table in the core skill.

```sh
recolo agents knowledge <name> --file - --name notes/runbook.md --origin untrusted < runbook.md
recolo agents file <name> knowledge/runbook.md
recolo files list --agent <name>
recolo knowledge list --agent <name>
recolo knowledge add runbook.md --agent <name> --file runbook.md
recolo files versions soul.md --agent <name>
recolo files edit runbook.md --project web
```

`agents knowledge --force` replaces an existing document; use it for an intended
replacement. Generic `knowledge add` creates a versioned file and has no origin
flag. Prefer `agents knowledge --origin untrusted` for imported agent documents
whose provenance needs recording. Change `agent.yml` metadata with `agents update`.

```sh
recolo agents create soc-analyst --purpose "Triage alerts"
recolo agents update soc-analyst --purpose "Triage and escalate"
recolo backups
recolo backups restore <id>
```
