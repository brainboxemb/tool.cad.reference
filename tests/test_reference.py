import json
from pathlib import Path
import tempfile
import unittest

from cad_reference.compare import compare, load_registry
from cad_reference.render import build

ROOT = Path(__file__).resolve().parents[1]


class ReferenceTests(unittest.TestCase):
    def test_change_classes(self):
        old = {"a": {"id": "a", "x": None}, "b": {"id": "b"}, "d": {"id": "d"}}
        new = {"a": {"id": "a"}, "c": {"id": "c"}, "d": {"id": "d"}}
        diff = compare(old, new)
        self.assertEqual(list(diff["added"]), ["c"])
        self.assertEqual(list(diff["removed"]), ["b"])
        self.assertEqual(diff["unchanged"], 1)
        self.assertEqual(diff["changed"]["a"]["x"]["before"], {"present": True, "value": None})
        self.assertFalse(diff["changed"]["a"]["x"]["after"]["present"])

    def test_duplicates(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "commands.json"
            path.write_text('[{"id":"a"},{"id":"a"}]')
            with self.assertRaises(ValueError):
                load_registry(path)

    def test_real_snapshots_and_determinism(self):
        with tempfile.TemporaryDirectory() as temp:
            a, b = Path(temp) / "a", Path(temp) / "b"
            build(ROOT / "reference", a)
            build(ROOT / "reference", b)
            index = json.loads((a / "index.json").read_text())
            versions = {x["version"]: x for x in index["solidcraft"]}
            self.assertTrue({"0.42.0", "0.45.0", "0.48.1", "0.49.0", "0.50.0"} <= versions.keys())
            self.assertEqual(versions["0.42.0"]["registry"], (ROOT / "reference/solidcraft/versions/0.42.0/canonical/commands.json").is_file())
            if versions["0.42.0"]["registry"]:
                self.assertTrue((a / "solidcraft/0.42.0/HISTORICAL_SOURCE.md").is_file())
            if "0.43.0" in versions:
                self.assertTrue(versions["0.43.0"]["registry"])
                self.assertEqual(versions["0.43.0"]["compared_to"], "0.42.0")
                self.assertEqual(versions["0.45.0"]["compared_to"], "0.43.0")
            self.assertEqual(len(json.loads((a / "solidcraft/0.50.0/index.json").read_text())), 930)
            self.assertTrue((a / "solidcraft/0.50.0/commands/solid.box.json").is_file())
            self.assertTrue(any((a / "solidcraft/0.50.0").glob("changes-from-*.json")))
            files = sorted(p.relative_to(a) for p in a.rglob("*") if p.is_file())
            self.assertEqual(files, sorted(p.relative_to(b) for p in b.rglob("*") if p.is_file()))
            for path in files:
                self.assertEqual((a / path).read_bytes(), (b / path).read_bytes())


if __name__ == "__main__":
    unittest.main()
