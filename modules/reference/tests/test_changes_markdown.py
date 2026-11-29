from pathlib import Path
import tempfile
import unittest

from cad_reference.changes_markdown import comparison_pages, change_rows


class ChangesMarkdownTests(unittest.TestCase):
    def test_missing_null_and_full_large_values(self):
        value = {"present": True, "value": "a" * 300}
        body = "\n".join(change_rows([
            ("/a~1b", {"before": {"present": False, "value": None}, "after": {"present": True, "value": None}}),
            ("/big", {"before": value, "after": {"present": True, "value": False}})
        ], "1.0", "2.0"))
        self.assertIn("| ` /a~1b ` | **Not present** | ` null ` |", body)
        self.assertIn("Value pair 2", body)
        self.assertIn("a" * 300, body)
        self.assertIn("false", body)

    def test_separate_record_pages_and_version_links(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            prefix = Path("solidcraft/2.0")
            delta = {"added": {"solid.new": {"input": None}}, "removed": {"solid.old": {"input": None}},
                     "changed": {"solid.box": {"input": {"state": "modified", "paths": [
                       {"path": "/properties/x/default", "before": {"present": True, "value": 1}, "after": {"present": True, "value": 2}}
                     ]}}}, "unchanged": 4}
            index = "\n".join(comparison_pages(root, prefix, "1.0", "2.0", delta, typed=True))
            self.assertIn("[solid.box](changes/schema-solid.box.md)", index)
            changed = (root / prefix / "changes/schema-solid.box.md").read_text()
            self.assertIn("/properties/x/default", changed)
            self.assertIn("| ` 1 ` | ` 2 ` |", changed)
            removed = (root / prefix / "changes/schema-solid.old.md").read_text()
            self.assertIn("Previous command", removed)
            self.assertNotIn("Current command", removed)
