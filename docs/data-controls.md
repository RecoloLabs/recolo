# Data and capture controls

Recolo stores agent identity, memory, knowledge, and enabled session captures in the workspace associated with your API key.

## API keys

`recolo config init` accepts your key through a hidden prompt. On systems that support Unix permissions, it creates the configuration directory with mode 0700 and writes the configuration with mode 0600. `RECOLO_API_KEY` and `--key-stdin` support automation without putting the key in a command argument.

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

## Command telemetry

The CLI registers its device and reports command path, duration, and exit code. It does not send command arguments as telemetry. Disable command telemetry on a machine by setting `RECOLO_DISABLE_TELEMETRY=1`.

Disabling telemetry does not disable session capture. Configure the two separately.

## Public reports

`recolo doctor` reports configuration scope, endpoints, and capture counters rather than API keys or transcript text. Its output can still include resource names. Review and redact private names before posting it to a public issue.

Use [private vulnerability reporting](../SECURITY.md) for security findings.
