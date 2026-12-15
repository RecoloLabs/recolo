# Recolo repository media

The missing-row demo follows the [sample CSV exporter](../examples/missing-row/README.md) through a Claude Code and Codex handoff. Its row counts, exit status, and regression failure come from running the included Python files. The workspace and session scenes use the sample project.

| Asset | Use |
| --- | --- |
| [recolo-mark-ink-animated.svg](./recolo-mark-ink-animated.svg) · [paper variant](./recolo-mark-paper-animated.svg) | Recolo mark drawn stroke by stroke on loop, for light and dark GitHub themes |
| [recolo-lockup-ink.svg](./recolo-lockup-ink.svg) | Forest Recolo wordmark on white in both GitHub themes |
| [recolo-lockup-paper.svg](./recolo-lockup-paper.svg) | White Recolo wordmark for dark brand surfaces |
| [hero-dark.svg](./hero-dark.svg) | Desktop README cover in both GitHub themes |
| [hero-dark-mobile.svg](./hero-dark-mobile.svg) | Narrow-screen README cover |
| [missing-row.gif](./missing-row.gif) | 20-second demo for GitHub |
| [missing-row.mp4](./missing-row.mp4) · [portrait cut](./missing-row-portrait.mp4) | Captioned video for sharing |
| [missing-row-social.png](./missing-row-social.png) · [SVG master](./missing-row-social.svg) | 1280 × 640 GitHub social preview |
| [social-preview.png](./social-preview.png) · [SVG](./social-preview.svg) | Earlier social card published on the CDN |
| [hero-light.svg](./hero-light.svg), [hero-light-mobile.svg](./hero-light-mobile.svg), [hero.svg](./hero.svg) | Previous illustration |
| [memory-cycle.gif](./memory-cycle.gif), [memory-cycle.png](./memory-cycle.png) | Previous illustration as a short animation and static frame |
| [console/](./console/) | Console captures reused from the recolo.sh landing page, dark theme |
| [cdn.json](./cdn.json) | Published media URLs, content types, byte sizes, and SHA-256 digests |

The media manifest identifies exact CDN copies of the animation and social card. It also includes an MP4 for sharing.

The SVG lettering is outlined so it renders without loading a font.

Set the social preview through the repository's GitHub settings. Adding the file to the repository does not configure that setting automatically. Preserve logo proportions and clear space when reusing the assets.
