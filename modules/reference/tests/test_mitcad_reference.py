import json
from pathlib import Path
import tempfile
import unittest

from cad_reference.mitcad_reference import build_backend
from cad_reference_mitcad.snapshot import validate_snapshot, schema_for
from cad_reference.content import mitcad_content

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
            item = build_backend(ROOT, dest / "mitcad")[0]
            base = dest / "mitcad/0.70.0"
            native = ROOT / "versions/0.70.0/commands/add_feature.json"
            self.assertEqual((base / "commands/add_feature.json").read_bytes(), native.read_bytes())
            self.assertEqual(json.loads((base / "schemas/add_feature.json").read_text()), schema_for(json.loads(native.read_text())))
            mitcad_content(dest, dest / "content", item)
            base = dest / "content/mitcad/0.70.0"
            command = (base / "commands/add_feature.md").read_text()
            self.assertIn("Native command JSON Schema", command)
            self.assertIn("../native-reference.md#fillet", command)
            self.assertIn("../native-reference.md#fitting-the-face-to-the-thread-mitcad1632", command)
            full = (base / "native-reference.md").read_text()
            metadata, end = json.JSONDecoder().raw_decode(full)
            self.assertEqual(metadata["nativeReferenceSource"], "mitcad/0.70.0/reference.md")
            self.assertEqual(metadata["nativeUpstreamCommit"], item["source"]["upstream_commit"])
            original = (dest / metadata["nativeReferenceSource"]).read_text()
            self.assertEqual(full[end + 2:], original.rstrip() + "\n")
            self.assertIn("native lookup gap", (base / "_index.md").read_text())
            self.assertIn("No schema or description is inferred", (base / "queries/autoselect_profiles.md").read_text())
            self.assertTrue((base / "features/box.md").is_file())
            self.assertTrue((base / "tools/model_command.md").is_file())

    def test_schema_inconsistency(self):
        with self.assertRaises(ValueError):
            schema_for([{"schema":{"type":"number"}},{"schema":{"type":"string"}}])
