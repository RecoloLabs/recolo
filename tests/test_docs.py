"""Catch broken local navigation and stale CDN references before publication."""
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class MediaLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("img", "source"):
            for name in ("src", "srcset"):
                if attrs.get(name):
                    self.links.append(attrs[name])


def heading_ids(text):
    headings = re.findall(r"^#{1,6}\s+(.+)$", text, re.M)
    return {re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-") for heading in headings}


class PublicDocsTests(unittest.TestCase):
    def test_local_markdown_links_and_media_resolve(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            text = path.read_text()
            parser = MediaLinks()
            parser.feed(text)
            links = re.findall(r"\[[^\]\n]*\]\(([^\s)]+)\)", text) + parser.links
            for link in links:
                url = urlsplit(link)
                if url.scheme or url.netloc:
                    continue
                with self.subTest(file=str(path.relative_to(ROOT)), link=link):
                    target = (path.parent / unquote(url.path)).resolve() if url.path else path
                    self.assertTrue(target.is_relative_to(ROOT), "link leaves public repository")
                    self.assertTrue(target.exists(), f"missing local target: {target}")
                    if url.fragment and target.suffix == ".md":
                        self.assertIn(unquote(url.fragment), heading_ids(target.read_text()))

    def test_cdn_manifest_matches_committed_assets(self):
        manifest = json.loads((ROOT / "assets/cdn.json").read_text())
        for entry in manifest["assets"]:
            with self.subTest(name=entry["name"]):
                self.assertTrue(entry["url"].startswith("https://"))
                if "local" not in entry:
                    continue
                payload = (ROOT / entry["local"]).read_bytes()
                self.assertEqual(entry["bytes"], len(payload))
                self.assertEqual(entry["sha256"], hashlib.sha256(payload).hexdigest())

    def test_product_source_is_not_in_public_tree(self):
        self.assertEqual([], list(ROOT.rglob("*.go")))


if __name__ == "__main__":
    unittest.main()
