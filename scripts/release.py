#!/usr/bin/env python3
"""Release helpers for the public Recolo CLI repo. Stdlib only.

  release.py notes  --version 0.1.0     print that CHANGELOG section
  release.py feed   --out feed.xml      rebuild the Atom feed from CHANGELOG + tags
  release.py verify --dir dist          check the assets checksums.txt must cover
  release.py readme --version X.Y.Z --dir dist  enable installs after verification
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHANGELOG = os.path.join(ROOT, "CHANGELOG.md")
SITE = "https://recolo.sh"
REPO = "recolohq/recolo"
EXPECTED_ASSETS = {
    f"recolo_{system}_{arch}.tar.gz"
    for system in ("linux", "darwin") for arch in ("amd64", "arm64")
} | {f"recolo_windows_{arch}.zip" for arch in ("amd64", "arm64")}


def die(msg: str) -> None:
    print(f"release: {msg}", file=sys.stderr)
    sys.exit(1)


def read_changelog() -> str:
    with open(CHANGELOG, encoding="utf-8") as fh:
        return fh.read()


def sections(text: str) -> dict[str, str]:
    """Map version -> body, keeping the heading out of the body."""
    out: dict[str, str] = {}
    current = None
    lines: list[str] = []
    for line in text.splitlines():
        m = re.match(r"^##\s+\[?([0-9][^\]\s]*)\]?", line)
        if m:
            if current:
                out[current] = "\n".join(lines).strip()
            current = m.group(1)
            lines = []
        elif current is not None:
            lines.append(line)
    if current:
        out[current] = "\n".join(lines).strip()
    return out


def notes(version: str) -> str:
    found = sections(read_changelog()).get(version.lstrip("v"))
    if found is None:
        die(f"CHANGELOG.md has no section for {version}")
    return found


def tag_dates() -> dict[str, str]:
    run = subprocess.run(
        ["git", "for-each-ref", "--format=%(refname:short) %(creatordate:iso-strict)", "refs/tags"],
        capture_output=True,
        text=True,
    )
    if run.returncode != 0:
        return {}
    dates = {}
    for line in run.stdout.splitlines():
        name, _, when = line.partition(" ")
        if when:
            dates[name.lstrip("v")] = when
    return dates


def escape(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def feed() -> str:
    entries = sections(read_changelog())
    dates = tag_dates()
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    items = []
    for version, body in entries.items():
        url = f"https://github.com/{REPO}/releases/tag/v{version}"
        updated = dates.get(version, now)
        html = "".join(f"<p>{escape(line.lstrip('- '))}</p>" for line in body.splitlines() if line.strip())
        items.append(
            f"  <entry>\n"
            f"    <id>{url}</id>\n"
            f"    <title>Recolo CLI v{version}</title>\n"
            f"    <link rel=\"alternate\" type=\"text/html\" href=\"{url}\"/>\n"
            f"    <updated>{updated}</updated>\n"
            f"    <content type=\"html\">{escape(html)}</content>\n"
            f"  </entry>"
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<feed xmlns="http://www.w3.org/2005/Atom">\n'
        f"  <id>https://github.com/{REPO}/blob/main/CHANGELOG.md</id>\n"
        "  <title>Recolo CLI Changelog</title>\n"
        "  <subtitle>Release notes for the Recolo CLI</subtitle>\n"
        "  <author><name>Recolo</name></author>\n"
        f"  <link rel=\"alternate\" type=\"text/html\" href=\"https://github.com/{REPO}/blob/main/CHANGELOG.md\"/>\n"
        f"  <link rel=\"self\" type=\"application/atom+xml\" href=\"{SITE}/feed.xml\"/>\n"
        f"  <updated>{now}</updated>\n" + "\n".join(items) + "\n</feed>\n"
    )


def verify(dist: str) -> str:
    """Verify the six installer assets and their actual SHA-256 digests."""
    try:
        with open(os.path.join(dist, "checksums.txt"), encoding="utf-8") as fh:
            lines = [line.strip() for line in fh if line.strip()]
    except OSError as exc:
        die(f"cannot read checksums.txt: {exc}")
    listed: dict[str, str] = {}
    for line in lines:
        match = re.fullmatch(r"([0-9a-fA-F]{64})\s+\*?([^\s/\\]+)", line)
        if not match:
            die("checksums.txt contains an invalid SHA-256 entry")
        digest, name = match.groups()
        if name in listed:
            die(f"checksums.txt lists {name} more than once")
        listed[name] = digest.lower()
    missing, extra = EXPECTED_ASSETS - listed.keys(), listed.keys() - EXPECTED_ASSETS
    if missing:
        die(f"checksums.txt is missing: {', '.join(sorted(missing))}")
    if extra:
        die(f"checksums.txt lists unexpected files: {', '.join(sorted(extra))}")
    present = set(os.listdir(dist))
    absent = EXPECTED_ASSETS - present
    if absent:
        die(f"dist is missing: {', '.join(sorted(absent))}")
    for name, expected_digest in listed.items():
        path = Path(dist) / name
        if path.is_symlink() or not path.is_file():
            die(f"archive is not a regular file: {name}")
        digest = hashlib.sha256()
        with path.open("rb") as archive:
            for chunk in iter(lambda: archive.read(1024 * 1024), b""):
                digest.update(chunk)
        if digest.hexdigest() != expected_digest:
            die(f"checksum mismatch for {name}")
    return f"verified {len(EXPECTED_ASSETS)} assets and SHA-256 digests"


def activate_install(version: str, dist: str, readme: Path) -> None:
    """The release job exposes install commands only after assets verify."""
    version = version.removeprefix("v")
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        die("README installation requires a stable X.Y.Z release")
    notes(version)
    verify(dist)
    text = readme.read_text(encoding="utf-8")
    start, end = "<!-- recolo:install:start -->", "<!-- recolo:install:end -->"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) > text.index(end):
        die("README installation markers are missing or ambiguous")
    install = f'''**macOS and Linux**

```bash
curl -fsSL https://raw.githubusercontent.com/{REPO}/main/install.sh | bash
```

**Windows PowerShell**

```powershell
irm https://raw.githubusercontent.com/{REPO}/main/install.ps1 | iex
```

The installer selects your platform and checks the archive against `checksums.txt` when available. [Manual downloads](https://github.com/{REPO}/releases/latest) · [Other installation options](./docs/installation.md).'''
    before, remainder = text.split(start)
    _, after = remainder.split(end)
    readme.write_text(before + start + "\n" + install + "\n" + end + after, encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_notes = sub.add_parser("notes")
    p_notes.add_argument("--version", required=True)
    p_feed = sub.add_parser("feed")
    p_feed.add_argument("--out", default=os.path.join(ROOT, "feed.xml"))
    p_verify = sub.add_parser("verify")
    p_verify.add_argument("--dir", default=os.path.join(ROOT, "dist"))
    p_readme = sub.add_parser("readme")
    p_readme.add_argument("--version", required=True)
    p_readme.add_argument("--dir", required=True)
    p_readme.add_argument("--out", default=os.path.join(ROOT, "README.md"))
    args = ap.parse_args()

    if args.cmd == "notes":
        print(notes(args.version))
    elif args.cmd == "feed":
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(feed())
        print(f"wrote {args.out}")
    elif args.cmd == "verify":
        print(verify(args.dir))
    elif args.cmd == "readme":
        activate_install(args.version, args.dir, Path(args.out))
        print(f"verified assets and updated {args.out}")


if __name__ == "__main__":
    main()
