import json
from pathlib import Path
import tempfile
import unittest
from cad_reference.markdown import text, code, fence, write_page
from cad_reference.schema_markdown import schema_markdown
from cad_reference.content import native_link


class MarkdownTests(unittest.TestCase):
    def test_native_markdown_and_route(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path("solidcraft/1.0.0/commands/solid.box.md")
            body = schema_markdown({"properties":{"length":{"type":"number"},"options":{"properties":{"enabled":{"type":"boolean"}},"required":["enabled"]}},"required":["length"]}, "Input JSON Schema")
            write_page(Path(temp), path, "solid.box", body)
            front, end = json.JSONDecoder().raw_decode((Path(temp)/path).read_text())
            self.assertEqual(front["url"], "/solidcraft/1.0.0/commands/solid.box.html")
            self.assertNotIn("referenceBody", front)
            self.assertIn("required in this object", (Path(temp)/path).read_text()[end:])
            self.assertEqual(native_link(path, Path("solidcraft/1.0.0/describe/solid.box.json")), "../../../../solidcraft/1.0.0/describe/solid.box.json")

    def test_untrusted_prose_and_fences(self):
        self.assertIn(r"\<script\>", text("<script>"))
        self.assertIn(r"\|", code("number | null"))
        self.assertTrue(fence("a ``` b").startswith("````json"))
        self.assertIn("Upstream returned null", "\n".join(schema_markdown(None, "Input")))
