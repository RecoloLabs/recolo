"""Exercise the public release gate without a GitHub account or real binaries."""
import contextlib
import hashlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("release", ROOT / "scripts/release.py")
release = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(release)
STABLE = next(iter(release.sections(release.read_changelog())))


class ReleaseGateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dist = Path(self.temp.name)
        entries = []
        for name in sorted(release.EXPECTED_ASSETS):
            payload = f"Public release fixture: {name}\n".encode()
            (self.dist / name).write_bytes(payload)
            entries.append(f"{hashlib.sha256(payload).hexdigest()}  {name}")
        self.checksums = self.dist / "checksums.txt"
        self.checksums.write_text("\n".join(entries) + "\n")

    def fails(self, action):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            action()

    def test_complete_release_verifies(self):
        self.assertIn("6 assets", release.verify(str(self.dist)))

    def test_corrupt_archive_is_rejected(self):
        (self.dist / "recolo_linux_amd64.tar.gz").write_bytes(b"corrupt")
        self.fails(lambda: release.verify(str(self.dist)))

    def test_missing_archive_is_rejected(self):
        (self.dist / "recolo_windows_arm64.zip").unlink()
        self.fails(lambda: release.verify(str(self.dist)))

    def test_missing_checksums_are_rejected(self):
        self.checksums.unlink()
        self.fails(lambda: release.verify(str(self.dist)))

    def test_duplicate_checksum_is_rejected(self):
        lines = self.checksums.read_text().splitlines()
        self.checksums.write_text("\n".join(lines + [lines[0]]) + "\n")
        self.fails(lambda: release.verify(str(self.dist)))

    def test_unexpected_or_unsafe_filename_is_rejected(self):
        for name in ("unexpected.zip", "../recolo_linux_amd64.tar.gz"):
            with self.subTest(name=name):
                original = self.checksums.read_text()
                self.checksums.write_text(original + "0" * 64 + "  " + name + "\n")
                self.fails(lambda: release.verify(str(self.dist)))
                self.checksums.write_text(original)

    def readme(self):
        path = self.dist / "README.md"
        path.write_text("Keep this introduction.\n<!-- recolo:install:start -->\nNot available.\n<!-- recolo:install:end -->\nKeep this guide.\n")
        return path

    def test_verified_release_enables_installs_idempotently(self):
        readme = self.readme()
        release.activate_install("v" + STABLE, str(self.dist), readme)
        text = readme.read_text()
        self.assertIn("install.sh | bash", text)
        self.assertIn("install.ps1 | iex", text)
        self.assertTrue(text.startswith("Keep this introduction."))
        self.assertTrue(text.endswith("Keep this guide.\n"))
        release.activate_install(STABLE, str(self.dist), readme)
        self.assertEqual(text, readme.read_text())

    def test_corrupt_release_never_changes_readme(self):
        readme = self.readme()
        original = readme.read_bytes()
        (self.dist / "recolo_linux_amd64.tar.gz").write_bytes(b"corrupt")
        self.fails(lambda: release.activate_install(STABLE, str(self.dist), readme))
        self.assertEqual(original, readme.read_bytes())

    def test_prerelease_cannot_enable_stable_installs(self):
        readme = self.readme()
        self.fails(lambda: release.activate_install(STABLE + "-rc.1", str(self.dist), readme))

    def test_missing_changelog_section_cannot_enable_installs(self):
        readme = self.readme()
        self.fails(lambda: release.activate_install("99.99.99", str(self.dist), readme))

    def test_ambiguous_markers_cannot_rewrite_readme(self):
        readme = self.readme()
        readme.write_text(readme.read_text() + "<!-- recolo:install:start -->\n")
        original = readme.read_bytes()
        self.fails(lambda: release.activate_install(STABLE, str(self.dist), readme))
        self.assertEqual(original, readme.read_bytes())

    def test_feed_links_to_existing_changelog_entries(self):
        xml = ET.fromstring(release.feed())
        ns = {"atom": "http://www.w3.org/2005/Atom"}
        entries = xml.findall("atom:entry", ns)
        self.assertGreater(len(entries), 0)
        for entry in entries:
            version = entry.findtext("atom:title", namespaces=ns).split()[-1].removeprefix("v")
            with self.subTest(version=version):
                link = entry.find("atom:link[@rel='alternate']", ns)
                self.assertEqual(
                    f"https://github.com/{release.REPO}/blob/main/CHANGELOG.md#{version.replace('.', '')}",
                    link.attrib["href"],
                )


if __name__ == "__main__":
    unittest.main()
