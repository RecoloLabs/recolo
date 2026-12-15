# Data and capture controls

Recolo stores agent identity, memory, knowledge, and enabled session captures in the workspace associated with your key. The full policy is at [recolo.sh/privacy](https://recolo.sh/privacy/).

## API keys

`recolo login` approves the machine in your browser and stores a session key that expires after seven days. `recolo api-login` accepts a console API key through a hidden prompt. On systems that support Unix permissions, it creates the configuration directory with mode 0700 and writes the configuration with mode 0600. `RECOLO_API_KEY` and `--key-stdin` support automation without putting the key in a command argument.

Keys have read, capture, or write scope. Use a key appropriate to the task. Revoke a compromised key in the console.

## Memory

Memory can contain entries you or an assistant save and learnings extracted from captured sessions. Recolo does not scan or mask secrets in those records. Keep credentials and private identifiers out of memory and examples.

## Session capture

Capture can include prompts, messages, tool inputs and outputs, and file content supplied by the coding tool. Review what a session may contain before enabling it.

```bash
recolo claude --dry-run
recolo claude capture status
recolo claude capture disable
```

Substitute the tool you configured for `claude`. Persistent hooks or plugins can forward ordinary sessions too. `--no-capture` skips a Recolo-managed launch; it does not disable future capture globally. Disabling capture stops future forwarding and does not delete already stored sessions.

## Learning from sessions

When you choose **Extract learnings** on a captured session in the console, Recolo sends the session's prompts and replies to a third-party model to find decisions, preferences, and lessons. Secrets are redacted before that text leaves Recolo. High-confidence, important findings are saved to memory. Some items wait in the Inbox for review, and low-confidence items are rejected. A workspace admin can enable extraction in **Settings › Policies**. [Learnings and the Inbox](https://docs.recolo.sh/memories/learnings-and-inbox).

## Command telemetry

The CLI reports the command name, selected flag names, duration, outcome, and CLI version and platform to Recolo. The device ID is used before and after sign-in. Registration also reports the email addresses configured in the machine's Git files. The execution payload omits command arguments and flag values. Older versions can send command arguments with API keys redacted. Command telemetry is separate from session capture.

## Public reports

`recolo check --details` reports configuration scope, endpoints, paths, and capture counters. Review the output and remove private names or paths before posting it to a public issue.

Use [private vulnerability reporting](../SECURITY.md) for security findings.
