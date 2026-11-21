# Skills

`skills/recolo/` is a copy of the skill embedded in the CLI release. It teaches a coding harness how to load an agent, search memory, and save decisions without redundant calls, and it carries the reference pages for setup, capture, and memory/file operations.

## Install

Use the CLI, not this directory, as the source of truth:

```bash
recolo skills list
recolo skills install recolo --target claude
recolo skills install --yes
```

`recolo skills install` writes the version embedded in the binary to each harness's skill directory, so it is always the version you are running. The copy here can lag a release; it exists so the skill can be read, reviewed, and diffed in public.

## Layout

```
skills/recolo/
├── SKILL.md
└── references/
    ├── capture.md
    ├── memory-and-files.md
    └── setup.md
```

`SKILL.md` is the entry point. The references are read only when the harness needs install, capture, or file-operation detail — keep them there rather than inlining them into `SKILL.md`.

## Supported harnesses

Claude Code, Codex, Pi, Cursor, and OpenCode.
