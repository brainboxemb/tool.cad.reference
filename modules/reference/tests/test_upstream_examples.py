import json
import unittest

from cad_reference.content import upstream_example_lines


class UpstreamExampleTests(unittest.TestCase):
    def test_string_example_already_in_reference_is_not_duplicated(self):
        self.assertEqual(upstream_example_lines('{"query": "box"}', 'Example: {"query": "box"}'), [])

    def test_structured_example_is_valid_json(self):
        example = {"query": "accessibility_analysis", "bodies": ["F2.b0"], "triangles": False}
        lines = upstream_example_lines(example, "Native description.")
        self.assertEqual(lines[0], "## Upstream example (not replay-verified)")
        self.assertEqual(json.loads(lines[2].split("\n", 1)[1].rsplit("\n", 1)[0]), example)

    def test_equivalent_native_json_is_not_duplicated(self):
        example = {"query": "test", "bodies": ["A"]}
        native = "Example:\n```json\n{\n  \"bodies\": [\"A\"], \"query\": \"test\"\n}\n```\n"
        self.assertEqual(upstream_example_lines(example, native), [])

    def test_missing_example_and_nonmatching_native_json(self):
        self.assertEqual(upstream_example_lines(None, "Native"), [])
        self.assertEqual(upstream_example_lines("", "Native"), [])
        self.assertTrue(upstream_example_lines({"query": "a"}, "```json\nnot JSON\n```"))
        self.assertTrue(upstream_example_lines({"query": "a"}, "```json\n{\"query\": \"b\"}\n```"))
