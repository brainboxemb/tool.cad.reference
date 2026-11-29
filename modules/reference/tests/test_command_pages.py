import json
from pathlib import Path
import tempfile
import unittest

from cad_reference.command_pages import detail, catalog


class CommandPageTests(unittest.TestCase):
    def test_exact_schema_and_absence(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            base = root / "solidcraft/1.0.0"
            (base / "commands").mkdir(parents=True)
            (base / "describe").mkdir()
            (base / "describe/solid.box.json").write_text(json.dumps([{"id":"solid.box","input":{"type":"object","properties":{"length":{"type":"number"}}},"output":{"type":"object"}}]))
            record = {"id":"solid.box","label":"Box","params":"length: <expr>","enabled":True}
            args = (base, "solidcraft", "1.0.0", record, [], root, lambda title, body: body)
            detail(*args)
            html = (base / "commands/solid.box.html").read_text()
            self.assertIn("Input JSON Schema", html)
            self.assertIn("Output JSON Schema", html)
            self.assertIn("length: &lt;expr&gt;", html)
            self.assertIn("solid.box.json", html)
            (base / "describe/solid.box.json").unlink()
            detail(*args)
            self.assertIn("Typed schema not captured", (base / "commands/solid.box.html").read_text())
            self.assertIn("commands/solid.box.html", catalog([record]))
