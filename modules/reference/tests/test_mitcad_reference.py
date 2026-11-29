import json
from pathlib import Path
import tempfile
import unittest

from cad_reference.mitcad_reference import validate_snapshot, build_backend, render_version, schema_for

ROOT = Path(__file__).resolve().parents[3] / "reference/mitcad"


class MitcadReferenceTests(unittest.TestCase):
    def test_native_coverage(self):
        manifest, records = validate_snapshot(ROOT / "versions/0.70.0")
        self.assertEqual(manifest["counts"], {"commands":345,"queries":177,"features":118})
        self.assertEqual(manifest["command_schema_count"], 343)
        self.assertEqual(manifest["tool_count"], 10)
        self.assertEqual(sum(map(len, manifest["lookup_gaps"].values())), 7)
        self.assertIn("error", records["queries"]["autoselect_profiles"]["pages"][0])

    def test_generated_reference(self):
        with tempfile.TemporaryDirectory() as temp:
            dest = Path(temp)
            item = build_backend(ROOT, dest)[0]
            base = dest / "0.70.0"
            native = ROOT / "versions/0.70.0/commands/add_feature.json"
            self.assertEqual((base / "commands/add_feature.json").read_bytes(), native.read_bytes())
            self.assertEqual(json.loads((base / "schemas/add_feature.json").read_text()), schema_for(json.loads(native.read_text())))
            render_version(base, item, lambda title, body: body)
            self.assertIn("Native command JSON Schema", (base / "commands/add_feature.html").read_text())
            self.assertIn("native lookup gap", (base / "index.html").read_text())
            self.assertIn("No schema or description is inferred", (base / "queries/autoselect_profiles.html").read_text())
            self.assertTrue((base / "features/box.html").is_file())
            self.assertTrue((base / "tools/model_command.html").is_file())

    def test_schema_inconsistency(self):
        with self.assertRaises(ValueError):
            schema_for([{"schema":{"type":"number"}},{"schema":{"type":"string"}}])
