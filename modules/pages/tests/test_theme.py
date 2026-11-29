from pathlib import Path
import unittest
from cad_reference_pages.theme import content_entry, navigation_data
import json
import tempfile
from cad_reference.history import history_html


class ThemeTests(unittest.TestCase):
    def test_exact_urls_and_body(self):
        html = '<html><title>A &amp; B</title><body><a href="x.json">Raw</a></body></html>'
        for route, expected, doc in [
            ("index.html", "/", "_index.md"),
            ("solidcraft/1.0.0/index.html", "/solidcraft/1.0.0/", "solidcraft/1.0.0/_index.md"),
            ("solidcraft/1.0.0/commands/solid.box.html", "/solidcraft/1.0.0/commands/solid.box.html", "solidcraft/1.0.0/commands/solid.box.md")]:
            path, data = content_entry(Path(route), html)
            self.assertEqual(path.as_posix(), doc)
            self.assertEqual(data["url"], expected)
            self.assertEqual(data["title"], "A & B")
            self.assertIn('href="x.json"', data["referenceBody"])
    def test_history_does_not_link_removed_commands(self):
        rows = [{"version":"1.0.0","present":True,"registry":"baseline","schema":{},"schema_compared":False},
                {"version":"2.0.0","present":False,"registry":"removed","schema":{},"schema_compared":False}]
        html = history_html(rows, "1.0.0", "solid.box")
        self.assertIn("removed", html)
        self.assertNotIn("2.0.0/commands", html)

    def test_scoped_navigation_uses_only_native_names(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            index = {"solidcraft":[{"version":"1.0.0","registry":True}],"mitcad":[{"version":"2.0.0","native_reference":True}]}
            (root / "index.json").write_text(json.dumps(index))
            for path, data in (("solidcraft/1.0.0",["solid.box","solid.cut","sketch.create"]),("mitcad/2.0.0",{"features":["box"],"commands":["add_feature"]})):
                dest = root / path
                dest.mkdir(parents=True)
                (dest / "index.json").write_text(json.dumps(data))
            result = navigation_data(root)
            self.assertEqual(result["solidcraft"]["categories"]["1.0.0"], [{"name":"sketch","count":1},{"name":"solid","count":2}])
            self.assertEqual(result["mitcad"]["categories"]["2.0.0"][0], {"name":"commands","count":1})
        _, data = content_entry(Path("solidcraft/1.0.0/commands/solid.box.html"), "<title>Box</title><body>Box</body>")
        self.assertEqual(data["referenceCategory"], "solid")
