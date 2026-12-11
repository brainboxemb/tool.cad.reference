import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from cad_reference.markdown import text, code, fence, native_fence, write_page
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

    def test_scoped_type_links_and_prose(self):
        schema = {
            "properties": {"length": {"$ref": "#/$defs/LengthExpr", "description": "Length.", "default": 1},
                           "other": {"$ref": "external.json#/$defs/LengthExpr"}},
            "$defs": {"LengthExpr": {"type": "number"}}
        }
        body = "\n".join(schema_markdown(schema, "Input JSON Schema"))
        self.assertIn("[` LengthExpr `](#input-json-schema-type-lengthexpr)", body)
        self.assertIn("#### Input JSON Schema type LengthExpr", body)
        self.assertEqual(body.count("](#input-json-schema-type-lengthexpr)"), 1)
        self.assertIn("Length. | default: ` 1 ` |", body)
        self.assertIn("not whether the value may be null", body)
        self.assertNotIn("Length.;", body)
        output = "\n".join(schema_markdown(schema, "Output JSON Schema"))
        self.assertIn("#output-json-schema-type-lengthexpr", output)

    def test_declared_constraints_are_separate_from_native_prose(self):
        from cad_reference.schema_markdown import field_table
        rows = field_table({
            "properties": {
                "opacity": {"type": ["number", "null"], "description": "Default: 1 in the plain-color case.",
                            "default": None, "minimum": 0, "maximum": 1},
                "other": {"type": "number", "description": "No declared default."},
                "nullable_required": {"type": ["number", "null"]},
            },
            "required": ["nullable_required"],
        })
        self.assertEqual(rows[0], "| Field | Type | Required here | Description | Constraints |")
        self.assertIn("| Yes |  |  |", rows[2])
        opacity = next(row for row in rows if row.startswith("| ` opacity `"))
        self.assertIn("| No | Default: 1 in the plain-color case. | default: ` null `; minimum: ` 0 `; maximum: ` 1 ` |", opacity)
        other = next(row for row in rows if row.startswith("| ` other `"))
        self.assertIn("| No | No declared default. |  |", other)

    def test_composed_object_variants_use_field_tables(self):
        schema = {
            "anyOf": [
                {
                    "description": "First result shape.",
                    "properties": {
                        "feature": {"type": "integer"},
                        "name": {"type": "string"},
                    },
                    "required": ["feature", "name"],
                    "type": "object",
                },
                {
                    "properties": {
                        "occurrences": {"type": ["array", "null"]},
                    },
                    "required": ["occurrences"],
                    "type": "object",
                },
            ]
        }
        body = "\n".join(schema_markdown(schema, "Output JSON Schema"))
        self.assertIn("### anyOf variant 1", body)
        self.assertIn("### anyOf variant 2", body)
        self.assertEqual(body.count("| Field | Type | Required here | Description | Constraints |"), 2)
        self.assertIn("| ` feature ` | ` integer ` | Yes |", body)
        self.assertIn("First result shape.", body)
        self.assertNotIn("- ` anyOf 1 `", body)

    def test_mixed_composition_keeps_structure_fallback(self):
        schema = {
            "anyOf": [
                {"properties": {"name": {"type": "string"}}, "type": "object"},
                {"type": "string"},
            ]
        }
        body = "\n".join(schema_markdown(schema, "Output JSON Schema"))
        self.assertIn("- ` anyOf 1 `", body)
        self.assertIn("- ` anyOf 2 `", body)
        self.assertNotIn("### anyOf variant 1", body)

    def test_array_type_markup(self):
        from cad_reference.schema_markdown import type_markdown
        self.assertEqual(type_markdown({"type": "array", "items": {"type": "string"}}, {}), "` array ` of (` string `)")

    def test_native_fence_keeps_full_markdown_and_byte_offsets(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path("example.md")
            value = {"description": "café", "integer": 900719925474099312345}
            block = native_fence(value, Path("native/example.json"), (0, "input"))
            self.assertEqual(block, fence(value))
            write_page(Path(temp), path, "Example", ["Préface", "", block, "", "After"])
            raw = (Path(temp) / path).read_bytes()
            front, end = json.JSONDecoder().raw_decode(raw.decode("utf-8"))
            body = raw[len(raw.decode("utf-8")[:end].encode("utf-8")) + 2:]
            descriptor = front["nativeBlocks"][0]
            self.assertEqual(descriptor["pointer"], [0, "input"])
            self.assertEqual(descriptor["source"], "native/example.json")
            extracted = body[descriptor["offset"]:descriptor["offset"] + descriptor["length"]]
            self.assertEqual(extracted, block.encode("utf-8"))
            self.assertEqual(hashlib.sha256(extracted).hexdigest(), descriptor["sha256"])
            self.assertEqual(body.decode("utf-8"), "Préface\n\n" + block + "\n\nAfter\n")
