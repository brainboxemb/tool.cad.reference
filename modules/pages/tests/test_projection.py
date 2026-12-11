import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from cad_reference_pages.projection import conventional_url, prepare_static, source_sha, store_bytes
from cad_reference_pages.theme import FORMAT


class ProjectionTests(unittest.TestCase):
    def test_route_convention(self):
        for path, expected in (
            ("content/_index.md", "/"),
            ("content/solidcraft/_index.md", "/solidcraft/"),
            ("content/solidcraft/0.61.0/commands/solid.box.md",
             "/solidcraft/0.61.0/commands/solid.box.html"),
            ("content/mitcad/0.86.0/changes.md", "/mitcad/0.86.0/changes.html"),
        ):
            self.assertEqual(conventional_url(Path(path)), expected)
        with self.assertRaises(ValueError):
            conventional_url(Path("solidcraft/commands.json"))

    def test_static_projection_preserves_bytes_and_checks_provenance(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "source"
            source.mkdir()
            (source / "REFERENCE_FORMAT.json").write_text(json.dumps(FORMAT))
            (source / "SOURCE_COMMIT.txt").write_text("a" * 40)
            (source / "content").mkdir()
            (source / "index.json").write_bytes(b'{"native": true}\n')
            static = prepare_static(source, root / "stage")
            self.assertEqual((static / "index.json").read_bytes(), b'{"native": true}\n')
            self.assertFalse((static / "content").exists())
            (source / "SOURCE_COMMIT.txt").write_text("invalid")
            with self.assertRaises(ValueError):
                source_sha(source)

    def test_shared_objects_distinguish_changed_content(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            same = store_bytes(b"same", root)
            self.assertEqual(same, store_bytes(b"same", root))
            self.assertEqual(same.stem, hashlib.sha256(b"same").hexdigest())
            self.assertNotEqual(same, store_bytes(b"different", root))
            self.assertEqual(len(list(root.iterdir())), 2)
