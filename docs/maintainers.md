# Preparing the public repository

The repository presents the CLI, its supported installation paths, and one complete memory workflow. Keep that first workflow usable before expanding the README.

## Repository presentation

Use this description:

```text
Self-improving memory for coding agents. Works with Claude Code, Codex, Cursor, OpenCode, Pi, Copilot, and Antigravity.
```

Set the website to `https://recolo.sh`. Topics: `ai-agents`, `agent-memory`, `llm`, `cli`, `developer-tools`, `claude-code`, `codex`, `cursor`, `mcp`. Turn the wiki off and Discussions on.

Upload [social-preview.png](../assets/social-preview.png) as the repository social preview in GitHub settings. GitHub does not automatically use an image from the README as the repository social preview. The [asset inventory](../assets/README.md) includes static and motion versions for sharing.

Keep Issues enabled and provide the labels used by the forms: `bug`, `capture`, `documentation`, and `enhancement`. Enable private vulnerability reporting before linking the security advisory channel publicly. The contribution guide explains what belongs here; the product source and license remain unchanged.

## Before opening downloads

- Verify that the public repository, sign-up page, console, and documentation are reachable without maintainer access.
- Complete sign-up and API-key creation with a fresh account. Verify the Settings → API keys path and key scopes.
- Publish release archives through the owning release automation. Do not create or modify releases manually.
- Let the public Release workflow verify all six archives and SHA-256 digests. For a stable version with a matching changelog section, it then adds direct installation commands to the README and refreshes the feed.
- Run the README workflow on fresh macOS, Linux, and Windows installations. Verify the selected workspace, save/load/search, and the coding-tool handoff.
- Check installer PATH guidance and recovery from an invalid key. Verify capture status and disable with a test session.

The README leads with `npm i -g @recolo/recolo`. Verify that npm's latest release runs `recolo --version` and the README workflow on each supported platform before publishing the npm instructions. The alternate `recolo.sh/install.sh` and `recolo.sh/install.ps1` URLs must resolve to this repository's installers and a verified stable binary release.

## Review and share

Read the README on GitHub in light and dark themes, on desktop and phone. Both hero variants must retain readable decision/source information. The motion example is explicitly illustrative and has a static alternative.

Share the complete save/load example and a direct link to Get started. Describe the result a developer can reproduce. Do not add fabricated usage counts, testimonials, performance claims, or open-source license badges.

At every release, copy `skills/recolo` from the CLI's embedded skill so the public copy teaches the same commands. Keep the command examples, skill references, data controls, and issue forms aligned with the binary. The public CI checks release gating and repository links; actual sign-up, authorization, and cross-platform install behavior still need verification against the published product.
