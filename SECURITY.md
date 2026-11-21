# Security Policy

Thanks for helping keep Recolo and its users safe.

## Reporting a vulnerability

**Do not open a public issue for a security problem.**

Report privately through GitHub's [private vulnerability reporting](https://github.com/fullhunt/recolo-cli/security/advisories/new). That channel is visible only to the maintainers.

Please include:

- What you found and why it matters
- A minimal reproduction, or the exact commands and configuration involved
- Affected `recolo --version`, OS, and architecture
- Whether an API key or customer data could have been exposed

If you cannot use GitHub advisories, open a normal issue that says only "I have a security report, please contact me" — with no details — and a maintainer will follow up.

## What is in scope

- The `recolo` CLI: installers, release archives, `checksums.txt`, and the release pipeline
- Commands that handle credentials, capture data, backups, or file contents
- Anything a user's API key, prompts, transcripts, or uploaded files could leak through
- The public docs and examples in this repository

Out of scope: the Recolo API and console (report those the same way; they are handled by the same team), and findings that require a compromised local machine or a modified binary.

## What to expect

- We acknowledge a report within three business days.
- We confirm or reject the finding, and agree on a disclosure date with you.
- We credit reporters in the advisory unless asked not to.

Please give us a reasonable window to ship a fix before publishing details.

## Supported versions

Only the latest release receives security fixes. Run `recolo --version` and upgrade with the installer if you are behind.

## Handling secrets

The CLI never prints API keys. `recolo doctor` reports scope, endpoints, and capture counters, not credentials or transcript contents. If you believe a key was exposed, revoke it in the console and create a new one.
