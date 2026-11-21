# AGENTS.md

Instructions for AI agents working in this repository. It is the public face of a closed-source CLI: documentation, installers, release metadata, and the issue tracker.

## Rules

- **No product source.** Do not add Go code, internal build logic, private repository URLs, internal hostnames, database details, or anything from the private CLI repository. Only the installer, release helper, and examples belong here.
- **Never invent install methods.** `install.sh`, `install.ps1`, and the release archives are the supported paths. If a release does not exist, say so rather than documenting a path that 404s.
- **Keep the asset contract stable.** [docs/releasing.md](docs/releasing.md) lists the archive names the installers depend on. Changing one breaks every existing install.
- **Releases arrive from the internal pipeline.** A merge to `main` in the private source repo builds and publishes here; the [Release](.github/workflows/release.yml) workflow verifies the assets and refreshes `feed.xml`. Never create, edit, or delete a release by hand, and never edit `feed.xml` by hand.
- **CHANGELOG is user-facing.** One `## X.Y.Z` section per release, plain language, no commit hashes, no internal ticket IDs. `scripts/release.py notes --version X.Y.Z` reads it, so a missing or misspelled heading breaks the release.
- **Issue templates are the intake.** Every public bug needs a version, a platform, and `recolo doctor` output. Capture issues need the harness and its version.

## Checks

```bash
python3 scripts/release.py notes --version 0.1.0
python3 -m py_compile scripts/release.py
bash -n install.sh
python3 -c "import yaml,glob; [yaml.safe_load(open(f)) for f in glob.glob('.github/**/*.yml', recursive=True)]"
```

## Don't

- Don't put an API key, a real workspace name, or a transcript excerpt in an example.
- Don't change the license without the owner.
