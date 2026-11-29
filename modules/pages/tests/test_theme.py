import json
from pathlib import Path
import tempfile
import unittest

from cad_reference_pages.theme import FORMAT, read_format, routes


class ThemeTests(unittest.TestCase):
    def test_native_markdown_routes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "REFERENCE_FORMAT.json").write_text(json.dumps(FORMAT))
            read_format(root)
            content = root / "content"
            for name, url in (("_index.md", "/"), ("solidcraft/1.0.0/_index.md", "/solidcraft/1.0.0/"),
                              ("solidcraft/1.0.0/commands/solid.box.md", "/solidcraft/1.0.0/commands/solid.box.html")):
                path = content / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(json.dumps({"title":name,"url":url}) + "\n\nOrdinary **Markdown**.")
            self.assertEqual(set(routes(content)), {"index.html","solidcraft/1.0.0/index.html","solidcraft/1.0.0/commands/solid.box.html"})
            (content / "bad.md").write_text(json.dumps({"url":"/bad.html","referenceBody":"<p>legacy</p>"}))
            with self.assertRaises(ValueError):
                routes(content)

    def test_incompatible_format(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                read_format(Path(temp))
