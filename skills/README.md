# Skills

The [Recolo skill](./recolo/SKILL.md) teaches coding tools to load an agent, search memory, and save decisions. This copy matches the skill bundled with CLI v0.1.4.

## Install

Use the CLI to install its bundled skill.

```bash
recolo skills list
recolo skills install recolo --target claude
recolo skills install --yes
```

`recolo skills install` writes the bundled copy into the selected tool's skill directory. See the [setup reference](./recolo/references/setup.md) for target names.

## Layout

```
skills/recolo/
├── SKILL.md
└── references/
    ├── capture.md
    ├── memory-and-files.md
    └── setup.md
```

`SKILL.md` is the entry point. The references are read only when the harness needs install, capture, or file-operation detail: keep them there rather than inlining them into `SKILL.md`.

## Supported harnesses

Claude Code, Codex, Pi, Cursor, GitHub Copilot CLI, OpenCode, and Antigravity.
