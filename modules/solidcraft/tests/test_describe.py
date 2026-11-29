import unittest

from cad_reference_solidcraft.describe import parse_batch


class DescribeTests(unittest.TestCase):
    def test_exact_null_is_evidence(self):
        rows = [{"id":"a","input":None,"output":None},{"id":"b","input":{"type":"object"},"output":False}]
        self.assertEqual(parse_batch(rows, ["a", "b"]), {"a":rows[0],"b":rows[1]})
    def test_reject_incomplete_and_duplicate(self):
        row = {"id":"a","input":None,"output":None}
        for payload in ([row], [row,row], [{"id":"a","input":None},row]):
            with self.assertRaises(ValueError):
                parse_batch(payload, ["a","b"])

    def test_complete_real_snapshot(self):
        import hashlib
        import json
        from pathlib import Path
        root = Path(__file__).resolve().parents[3] / "reference/solidcraft/versions/0.50.0"
        manifest = json.loads((root / "DESCRIBE_SOURCE.json").read_text())
        registry = root / "commands.json"
        ids = {row["id"] for row in json.loads(registry.read_text())}
        paths = {p.stem: p for p in (root / "describe").glob("*.json")}
        self.assertEqual(set(paths), ids)
        self.assertEqual(manifest["registry_sha256"], hashlib.sha256(registry.read_bytes()).hexdigest())
        records = [parse_batch(json.loads(path.read_text()), [key])[key] for key, path in paths.items()]
        self.assertEqual(manifest["command_count"], len(records))
        self.assertEqual(manifest["input_schema_count"], sum(row["input"] is not None for row in records))
        self.assertEqual(manifest["output_schema_count"], sum(row["output"] is not None for row in records))
