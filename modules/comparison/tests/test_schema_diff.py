import json
from pathlib import Path
import tempfile
import unittest

from cad_reference_comparison.schema import compare_schemas, path_changes, render_schema_diff, load_complete


class SchemaDiffTests(unittest.TestCase):
    def test_null_and_added_removed(self):
        before = {"a":{"input":None,"output":False},"b":{"input":None,"output":None}}
        after = {"a":{"input":{"type":"object"},"output":False},"c":{"input":None,"output":None}}
        result = compare_schemas(before, after)
        self.assertEqual(list(result["added"]), ["c"])
        self.assertEqual(list(result["removed"]), ["b"])
        self.assertEqual(result["changed"]["a"]["input"]["state"], "introduced")
        self.assertNotIn("output", result["changed"]["a"])
        self.assertIn("introduced", render_schema_diff(result, "1.0.0", "2.0.0"))
    def test_pointer_and_missing_vs_null(self):
        result = path_changes({"x/y": {"a~b": None}}, {"x/y": {}})
        self.assertEqual(result[0]["path"], "/x~1y/a~0b")
        self.assertEqual(result[0]["before"], {"present":True,"value":None})
        self.assertEqual(result[0]["after"], {"present":False,"value":None})
        self.assertEqual(path_changes({"a":1,"b":2}, {"b":2,"a":1}), [])
        self.assertNotEqual(path_changes([1,2], [2,1]), [])
    def test_incomplete_capture_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)
            (path / "commands.json").write_text("[]")
            (path / "DESCRIBE_SOURCE.json").write_text(json.dumps({"registry_sha256":"bad"}))
            with self.assertRaises(ValueError):
                load_complete(path, {"a":{}})
