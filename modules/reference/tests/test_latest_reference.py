import json
from pathlib import Path
import tempfile
import unittest

from cad_reference.render import build

ROOT = Path(__file__).resolve().parents[3] / "reference"


class LatestReferenceTests(unittest.TestCase):
    def test_latest_scope_retains_exact_adjacent_changes(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "latest"
            build(ROOT, out, latest_only=True)
            index = json.loads((out / "index.json").read_text())
            self.assertEqual((out / "PAGES_SCOPE.txt").read_text().strip(), "latest-reference-v1")
            nav = json.loads((out / "data/reference_navigation.json").read_text())
            for backend, entries in index.items():
                self.assertEqual(len(entries), 1)
                item = entries[0]
                version = item["version"]
                previous = item["compared_to"] if backend == "solidcraft" else item["native_compared_to"]
                base = out / backend / version
                self.assertEqual({p.name for p in (out / backend).iterdir()}, {version})
                self.assertEqual(nav[backend]["versions"], [version])
                content = out / "content" / backend / version
                self.assertTrue((content / "_index.md").is_file())
                self.assertTrue((content / "changes.md").is_file())
                self.assertFalse((out / "content" / backend / previous).exists())
                self.assertIn(previous, (content / "changes.md").read_text())
                if backend == "solidcraft":
                    self.assertTrue((base / f"changes-from-{previous}.json").is_file())
                    self.assertTrue((base / f"schema-changes-from-{previous}.json").is_file())
                    command = (content / "commands/solid.box.md").read_text()
                    self.assertNotIn(f"../../{previous}/commands/", command)
                    self.assertEqual((base / "describe/solid.box.json").read_bytes(),
                                     (ROOT / backend / "versions" / version / "describe/solid.box.json").read_bytes())
                else:
                    self.assertTrue((base / f"native-changes-from-{previous}.json").is_file())
                    self.assertEqual((base / "commands/add_feature.json").read_bytes(),
                                     (ROOT / backend / "versions" / version / "commands/add_feature.json").read_bytes())
