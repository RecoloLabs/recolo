# Data and capture controls

Recolo stores agent identity, memory, knowledge, and enabled session captures in the workspace associated with your key. The full policy is at [recolo.sh/privacy](https://recolo.sh/privacy/).

## API keys

`recolo login` approves the machine in your browser and stores a session key that expires after seven days. `recolo config init` accepts a console API key through a hidden prompt. On systems that support Unix permissions, it creates the configuration directory with mode 0700 and writes the configuration with mode 0600. `RECOLO_API_KEY` and `--key-stdin` support automation without putting the key in a command argument.

Keys have read, capture, or write scope. Use a key appropriate to the task. Revoke a compromised key in the console.

## Memory

Memory and knowledge contain what you or an assistant explicitly save. Recolo does not scan or mask secrets in those records. Keep credentials and private identifiers out of memory and examples.

## Session capture

Capture can include prompts, messages, tool inputs and outputs, and file content supplied by the coding tool. Review what a session may contain before enabling it.

```bash
recolo claude --dry-run
recolo claude capture status
recolo claude capture disable
```

Substitute the tool you configured for `claude`. Persistent hooks or plugins can forward ordinary sessions too. `--no-capture` skips a Recolo-managed launch; it does not disable future capture globally. Disabling capture stops future forwarding and does not delete already stored sessions.

## Learning from sessions

When you choose **Extract learnings** on a captured session in the console, Recolo sends the session's prompts and replies to a third-party model to find decisions, preferences, and lessons. Secrets are redacted before that text leaves Recolo. Items stated clearly and worth keeping are saved to memory; everything else waits in the Inbox for your review. Nothing is analyzed until someone asks for it. [Learnings and the Inbox](https://docs.recolo.sh/memories/learnings-and-inbox).

## Command telemetry

The CLI registers its device and reports each command line, its duration, and its exit code. API keys are redacted before sending: the value after `--key` and any argument that looks like a Recolo key are replaced with `[redacted]`. Other text you type on the command line, such as memory text or a search query, is included. Disable command telemetry on a machine by setting `RECOLO_DISABLE_TELEMETRY=1`.

Disabling telemetry does not disable session capture. Configure the two separately.

## Public reports

`recolo doctor` reports configuration scope, endpoints, and capture counters rather than API keys or transcript text. Its output can still include resource names. Review and redact private names before posting it to a public issue.

Use [private vulnerability reporting](../SECURITY.md) for security findings.
