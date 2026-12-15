# Maintaining the GitHub repository

## Prepare the repository

Use the description “Self-improving memory for coding agents. Bring the fixes and decisions you worked out in Claude Code into your next Codex session.” Set the website to `https://recolo.sh`. Keep Issues and Discussions enabled. The issue forms use the `bug`, `capture`, `documentation`, and `enhancement` labels.

Set the repository's social preview to [missing-row-social.png](../assets/missing-row-social.png). Open the README on desktop and mobile, play the demo, and follow [the handoff](../examples/missing-row/README.md) in a sample workspace. For the pinned Discussion, use “What did you have to explain to your coding agent twice?”

## Publish a release

1. Add a changelog section matching the version. Publish the six platform archives and `checksums.txt` through the release build.
2. The [Release workflow](../.github/workflows/release.yml) verifies the assets and regenerates the Atom feed. For a stable release, it also refreshes the install commands in the README.
3. Check the branded shell and PowerShell downloads, the latest release assets, and the docs while signed out of GitHub.
4. Run [Get started](./getting-started.md) on fresh macOS, Linux, and Windows installs. Check sign-in, workspace selection, the decision in `memory.md`, and recall in Codex. Verify that capture can be enabled and stopped.
5. Copy the skill from the released CLI so the [public skill](../skills/README.md) matches the version users install. Check new commands against the release before updating examples and issue forms.

The security policy uses the published Recolo security email. When private vulnerability reporting is enabled and reachable, link the GitHub form from the policy as an additional option.
