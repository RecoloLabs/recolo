# Get started

Use a fictional billing service to try Recolo. You'll save a dependency decision from the terminal, load it again, and ask Codex to use it when planning how to retry failed charges.

## Install and sign in

[Install the Recolo CLI](./installation.md) for macOS, Linux, or Windows. Run `recolo`, sign in or create an account in the browser, and approve this machine. Return to the terminal to check the workspace and review capture setup for your coding tools.

## Save and load a decision

Use a workspace where the example agent name is available.

```bash
recolo agents create billing-service --purpose "Maintain billing and charge retries"
recolo agents remember billing-service \
  "Keep billing-service free of new packages. Each one needs a security review." \
  --long-term --section decisions --origin owner
recolo agents load billing-service
```

Look for the dependency decision in `memory.md` in the output. You can also find it with `recolo memory search "billing-service packages"`.

## Pick it up in Codex

With Codex installed, add the Recolo MCP server and authenticate it to the same workspace.

```bash
recolo mcp install --target codex
codex mcp login recolo
```

Open a new Codex session and ask:

> Look up the billing-service dependency decision in Recolo. Our billing service already has a job queue. How should failed charges retry?

Look for a plan that uses the existing queue and respects the dependency decision. [Codex setup](https://docs.recolo.sh/guides/codex) covers configuration and troubleshooting.

## Learn from a captured session

To see a learning with a source session, start this version of the example without the manually saved decision.

1. Use a coding tool you connected during first-run setup.
2. In a Claude Code session, discuss the billing-service rule on new packages. Open the captured session under **Sessions** in the [console](https://console.recolo.sh) and associate it with your sample agent.
3. With extraction enabled in **Settings › Policies**, choose **Session actions › Extract learnings**. Recolo saves clear, important items to memory. The **Inbox** holds items you can approve or reject.
4. Ask Codex to retrieve the decision and its source. A learning saved from a captured session can point back to that session.

The landing walkthrough shows how Recolo can keep a finding from a failed test, such as an export that silently stops at 10,000 rows, and how to reproduce the issue with `make export-fixture`. [Landing site examples](https://recolo.sh/#learnings-title)

## Next steps

- [Capture setup by tool](https://docs.recolo.sh/session-capturing)
- [Learnings and the Inbox](https://docs.recolo.sh/memories/learnings-and-inbox)
- [MCP setup](https://docs.recolo.sh/mcp)
- [CLI reference](https://docs.recolo.sh/cli/overview)
- [API quickstart](../examples/api/README.md)

If setup or capture fails, run `recolo check --details` and see [common issues](https://docs.recolo.sh/support/common-issues).
