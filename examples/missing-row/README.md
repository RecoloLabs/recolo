# Find the missing row

This sample exporter drops a row and still exits successfully. Use it to try a handoff from Claude Code to a fresh Codex session. The question for the second agent is whether it can find the earlier investigation in Recolo and use it to choose a regression test.

## Run the fixture

With Python 3, copy [export.py](./export.py) into an empty working directory. Run these two commands there. On Windows, use `py -3` in place of `python3`.

```sh
python3 export.py 10000
python3 export.py 10001
```

The second run prints:

```text
10,001 rows in.
10,000 rows out.
```

The script generates numbered records, writes a temporary CSV, and counts the records it actually wrote. Both runs exit with status zero. From this example directory, `make export-fixture` runs the second case.

## Connect the two sessions

1. [Install Recolo](../../docs/installation.md). Run `recolo login` and `recolo status` to select and check a sample workspace. Run `recolo setup` and approve capture for the tools you want to connect.
2. In the [console](https://console.recolo.sh), enable **Settings › Policies › Extract learnings** for the sample workspace. A workspace admin can change this setting. It starts off.
3. Create a new agent in that workspace with `recolo agents create export-lab --purpose "Investigate sample export failures"`. If you have used this name before, choose a fresh name and substitute it below.
4. Make Recolo searchable in Codex. Run `recolo mcp install --target codex`, then `codex mcp login recolo` and authorize the same workspace. [Codex setup](https://docs.recolo.sh/guides/codex)

## Investigate in Claude Code

In the directory containing only the exporter, run `recolo claude --agent export-lab`. Give Claude Code this prompt:

> Our CSV export is losing rows. Reproduce the first failing case and explain why the job still reports success. Leave the code as it is.

Ask it to confirm the boundary with a run on either side. End the session. In the console, open its captured **Session**, confirm the agent is **export-lab**, and choose **Session actions › Extract learnings**. Look in that agent's **Memory** for the finding and its source. If the item is pending in the **Inbox**, review it and approve it to **export-lab**. Start the next step once the finding is saved.

## Pick it up in Codex

Open a fresh Codex session in the same directory. Give it this prompt:

> Check Recolo for what the export-lab agent learned about missing exports. Show the source you found, then add and run a regression test for the missing rows. Leave the exporter unchanged.

Check the order of events. First comes a Recolo lookup returning the finding from the Claude Code session. Then comes a test whose input crosses the boundary, and a failure showing that the exporter loses a record. If the lookup is empty, check the workspace, the agent name, and the saved finding before retrying. [Learnings and the Inbox](https://docs.recolo.sh/memories/learnings-and-inbox)

To compare tests, copy [check_boundary.py](./check_boundary.py) beside the exporter and run `python3 check_boundary.py`. The test asks for the last ID written and fails with `AssertionError: 10000 != 10001`. It will pass when the exporter writes the final page.
