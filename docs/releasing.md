# Releasing

The build runs in the private CLI repository. This repository only holds the public release record, the installers, and the notes.

## Asset contract

The installers and `scripts/release.py verify` depend on these names. They contain no version, so `releases/latest/download` resolves without an API call.

| Asset | Contents |
| --- | --- |
| `recolo_linux_amd64.tar.gz` | `recolo`, `README.md`, `LICENSE.md`, `THIRD-PARTY-NOTICES` |
| `recolo_linux_arm64.tar.gz` | same |
| `recolo_darwin_amd64.tar.gz` | same |
| `recolo_darwin_arm64.tar.gz` | same |
| `recolo_windows_amd64.zip` | `recolo.exe`, the same docs |
| `recolo_windows_arm64.zip` | same |
| `checksums.txt` | `sha256  filename`, one line per asset |

Tags are `vX.Y.Z` and must match a `## X.Y.Z` section in [CHANGELOG.md](../CHANGELOG.md). `scripts/release.py notes --version X.Y.Z` prints that section for the release body.

## Flow

1. Work lands on `dev`; the pull request into `main` is the release candidate.
2. On merge, the private pipeline runs its tests and builds all six archives with `-trimpath`, `-buildvcs=false`, and version ldflags.
3. The build dispatches to this repository:

```bash
gh api repos/fullhunt/recolo-cli/dispatches \
  -f event_type=recolo-release \
  -f "client_payload[version]=$VERSION"
```

4. The [`Release`](../.github/workflows/release.yml) workflow creates tag `vX.Y.Z` and the release with notes from the changelog. It is idempotent: an existing release is left alone.
5. The build uploads the assets to that release, then verifies:

```bash
gh release upload "v$VERSION" dist/* --repo fullhunt/recolo-cli --clobber
python3 scripts/release.py verify --dir dist
```

The upload step needs a fine-grained token with `contents: write` on `fullhunt/recolo-cli`. Do not hand-assemble a release: if `verify` fails, the installers are broken for everyone.

6. Refresh the feed from `main` once the release exists:

```bash
python3 scripts/release.py feed
git add feed.xml && git commit -m "release: feed for v$VERSION" && git push
```

## Local checks

Run these before dispatching. They need no network beyond GitHub.

```bash
python3 scripts/release.py notes --version 0.1.0    # section exists
bash -n install.sh                                   # installer parses
shellcheck install.sh                                # if installed
```

For a full dry run, create the release from a tag, upload the assets, and install from `--version` on each platform. Delete the draft release afterwards.
