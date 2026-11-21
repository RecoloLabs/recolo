#!/usr/bin/env python3
"""Release helpers for the public Recolo CLI repo. Stdlib only.

  release.py notes  --version 0.1.0     print that CHANGELOG section
  release.py feed   --out feed.xml      rebuild the Atom feed from CHANGELOG + tags
  release.py verify --dir dist          check the assets checksums.txt must cover
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHANGELOG = os.path.join(ROOT, "CHANGELOG.md")
SITE = "https://recolo.sh"
REPO = "fullhunt/recolo-cli"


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
    """Every expected archive must appear in checksums.txt, and no extra lines."""
    try:
        with open(os.path.join(dist, "checksums.txt"), encoding="utf-8") as fh:
            listed = {line.split()[-1] for line in fh if line.strip()}
    except OSError as exc:
        die(f"cannot read checksums.txt: {exc}")
    expected = {f"recolo_{os}_{arch}.tar.gz" for os in ("linux", "darwin") for arch in ("amd64", "arm64")}
    expected |= {f"recolo_windows_{arch}.zip" for arch in ("amd64", "arm64")}
    missing, extra = expected - listed, listed - expected
    if missing:
        die(f"checksums.txt is missing: {', '.join(sorted(missing))}")
    if extra:
        die(f"checksums.txt lists unexpected files: {', '.join(sorted(extra))}")
    present = set(os.listdir(dist))
    absent = expected - present
    if absent:
        die(f"dist is missing: {', '.join(sorted(absent))}")
    return f"verified {len(expected)} assets"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_notes = sub.add_parser("notes")
    p_notes.add_argument("--version", required=True)
    p_feed = sub.add_parser("feed")
    p_feed.add_argument("--out", default=os.path.join(ROOT, "feed.xml"))
    p_verify = sub.add_parser("verify")
    p_verify.add_argument("--dir", default=os.path.join(ROOT, "dist"))
    args = ap.parse_args()

    if args.cmd == "notes":
        print(notes(args.version))
    elif args.cmd == "feed":
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(feed())
        print(f"wrote {args.out}")
    else:
        print(verify(args.dir))


if __name__ == "__main__":
    main()
