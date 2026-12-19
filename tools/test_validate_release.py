from pathlib import Path
import shutil
import tempfile
import unittest

from validate_release import ROOT, validate


class ReleaseValidationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for directory in ("plugins", "profiles"):
            shutil.copytree(ROOT / directory, self.root / directory)

    def test_release_tag_matches_plugin_version(self):
        validate(self.root)
        with self.assertRaisesRegex(ValueError, "Release tag must match"):
            validate(self.root, "v0.0.0")

    def test_missing_studio_reference_blocks_release(self):
        reference = self.root / "profiles/assistance/noda-catalog/references/catalog-search.md"
        reference.unlink()
        with self.assertRaisesRegex(ValueError, "missing or invalid reference"):
            validate(self.root)

    def test_plugin_name_matches_its_directory(self):
        path = self.root / "plugins/noda-mcp/skills/noda-catalog/SKILL.md"
        path.write_text(path.read_text().replace("name: noda-catalog", "name: noda-other"))
        with self.assertRaisesRegex(ValueError, "invalid frontmatter"):
            validate(self.root)
