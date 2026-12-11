import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from cad_reference_pages.pilot import conventional_url, prepare_scope
from cad_reference_pages.theme import FORMAT


def fixture(scope, body):
    scope.mkdir()
    (scope / "REFERENCE_FORMAT.json").write_text(json.dumps(FORMAT))
    (scope / "SOURCE_COMMIT.txt").write_text("a" * 40)
    (scope / "index.json").write_bytes(b'{"native": true}\n')
    doc = scope / "content/_index.md"
    doc.parent.mkdir()
    doc.write_text(json.dumps({"url": "/", "title": "Home", "type": "reference"}) + "\n\n" + body)
    return doc


class PilotTests(unittest.TestCase):
    def test_identical_markdown_shared_and_native_bytes_preserved(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            main = fixture(root / "main", "Hello **world**.")
            dev = fixture(root / "dev", "Hello **world**.")
            objects = root / "objects"
            for lane, doc in (("main", main), ("dev", dev)):
                stage = root / (lane + "-stage")
                self.assertEqual(set(prepare_scope(doc.parent.parent, stage, objects,
                                                   asset_root="/ref/")), {"index.html"})
                raw = doc.read_bytes()
                name = hashlib.sha256(raw).hexdigest() + ".md"
                self.assertEqual((objects / name).read_bytes(), raw)
                stub = json.loads((stage / "content/_index.md").read_text())
                self.assertEqual(stub["pilotObject"], "/ref/_documents/" + name)
                self.assertEqual(stub["pilotSource"], "content/_index.md")
                self.assertEqual((stage / "static/index.json").read_bytes(), b'{"native": true}\n')
                self.assertFalse((stage / "static/_pilot/routes.json").exists())
            self.assertEqual(len(list(objects.iterdir())), 1)
            self.assertEqual(main.read_bytes(), dev.read_bytes())

    def test_different_markdown_keeps_distinct_objects(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            objects = root / "objects"
            for lane in ("main", "dev"):
                doc = fixture(root / lane, lane)
                prepare_scope(doc.parent.parent, root / (lane + "-stage"), objects, asset_root="/ref/")
            self.assertEqual(len(list(objects.iterdir())), 2)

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

    def test_nonconventional_route_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            doc = fixture(root / "main", "Home")
            (doc.parent / "other.md").write_text(
                json.dumps({"url": "/unexpected.html", "title": "Other"}) + "\n\nOther")
            with self.assertRaisesRegex(ValueError, "Non-conventional pilot route"):
                prepare_scope(root / "main", root / "stage", root / "objects",
                              asset_root="/ref/")
