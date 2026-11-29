import unittest

from cad_reference.schema_view import property_table, schema_section, type_text
from cad_reference.mitcad_reference import native_markdown


class SchemaViewTests(unittest.TestCase):
    def test_explicit_required_and_default(self):
        html = property_table({"properties":{"optional":{"type":"boolean","default":False},"size":{"$ref":"#/$defs/Length","description":"<size>"}}, "required":["size"]})
        self.assertLess(html.index("<code>size</code>"), html.index("<code>optional</code>"))
        self.assertIn("Required", html)
        self.assertIn("Not required here", html)
        self.assertIn("Default: <code>false</code>", html)
        self.assertIn("&lt;size&gt;", html)
        self.assertIn("<code>Length</code>", html)

    def test_exact_schema_retained(self):
        html = schema_section({"type":"object","$defs":{"N":{"type":"number"}},"properties":{"x":{"anyOf":[{"type":"number"},{"type":"null"}]}}}, "Input JSON Schema")
        self.assertIn("number | null", html)
        self.assertIn("Referenced types (1)", html)
        self.assertIn("Exact Input JSON Schema (JSON)", html)
        self.assertIn("conditional requirements", html)
        self.assertIn("Upstream returned null", schema_section(None, "Output"))
        self.assertEqual(type_text(False), "never")

    def test_nested_alternatives_and_required_fields(self):
        html = property_table({"properties":{"rule":{"type":"object","properties":{"effect":{"oneOf":[{"properties":{"type":{"const":"drive_parameter"},"expression":{"type":"string"}},"required":["expression"]},{"type":"null"}]}}}}})
        self.assertIn("Structure", html)
        self.assertIn("oneOf 1", html)
        self.assertIn("drive_parameter", html)
        self.assertIn("Required in this object", html)
        self.assertIn("<code>expression</code>", html)

    def test_markdown_is_readable_and_html_escaped(self):
        html = native_markdown("**Field**\n\n| A | B |\n|---|---|\n| x | y |\n\n<script>alert(1)</script>")
        self.assertIn("<strong>Field</strong>", html)
        self.assertIn("<table>", html)
        self.assertNotIn("<script>", html)
