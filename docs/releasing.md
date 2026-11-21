# Releasing

Code lives in the private repository `recolohq/recolo-cli-internal`. Pushing to its `main` triggers the build, which publishes here. This repository holds the public face: installers, notes, examples, and the issue tracker.

```
recolo-cli-internal (main)  ──build──▶  release vX.Y.Z in recolohq/recolo
                                        ├── recolo_linux_amd64.tar.gz
                                        ├── ... six archives
                                        └── checksums.txt
```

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

Tags are `vX.Y.Z`. Notes come from the internal changelog; the public [CHANGELOG.md](../CHANGELOG.md) must carry the same section, because the feed and the release page both point at it.

## The internal half

On `main` in `recolo-cli-internal`, the release job needs a fine-grained token with `contents: write` on `recolohq/recolo` (stored as `RECOLO_RELEASE_TOKEN` there). Two viable shapes:

**A. The internal job creates the release and uploads.**

```bash
gh release create "v$VERSION" --repo recolohq/recolo \
  --title "Recolo CLI v$VERSION" --notes-file notes.md --target main
gh release upload "v$VERSION" dist/* --repo recolohq/recolo --clobber
```

**B. The internal job dispatches, this repository creates it.** The [`Release`](../.github/workflows/release.yml) workflow accepts a `repository_dispatch` of type `recolo-release` with `version` in the payload and creates the release record; the internal job uploads assets afterwards.

Either way the archives must be built with `-trimpath`, `-buildvcs=false`, and the version ldflags, and `checksums.txt` must cover exactly the six archives. A goreleaser configuration that satisfies this:

```yaml
version: 2
archives:
  - formats: [tar.gz]
    name_template: "recolo_{{ .Os }}_{{ .Arch }}"
    format_overrides:
      - goos: windows
        formats: [zip]
checksum:
  name_template: checksums.txt
```

## What this repository does on a release

`.github/workflows/release.yml` runs on a published release:

1. Waits for `checksums.txt` to appear (the assets arrive after the release record).
2. Runs `scripts/release.py verify` against the downloaded assets — the same contract the installers use.
3. Regenerates `feed.xml` from `CHANGELOG.md` and commits it.

A failed verification fails the workflow. Do not hand-assemble a release: if `verify` fails, `install.sh` is broken for everyone on the next release.

## Local checks before dispatching

```bash
python3 scripts/release.py notes --version 0.1.0    # CHANGELOG section exists
python3 -m py_compile scripts/release.py
bash -n install.sh
shellcheck install.sh
```

For a full dry run, publish a draft release, upload the assets, install from `--version` on each platform, then delete the draft.
