import unittest

from cad_reference.native_markdown import rebase_fragments


class NativeMarkdownTests(unittest.TestCase):
    def test_fragment_links_rebase_without_changing_examples(self):
        original = (
            "[one](#heading) and [two](#other \"title\")\n"
            "| [table](#field) | " + "\x60[example](#literal)\x60" + " |\n"
            "[external](https://example.invalid/#anchor) [relative](a.md#anchor)\n"
            "\\[escaped\\](#literal)\n"
            "\x60\x60\x60md\n[code](#not-a-link)\n\x60\x60\x60\n"
            "~~~~\n[code](#not-a-link)\n~~~\n[still code](#literal)\n~~~~\n"
            "[last](#last)\n"
        )
        expected = original.replace("](#heading)", "](../native-reference.md#heading)")
        for fragment in ("other", "field", "last"):
            expected = expected.replace("](#" + fragment, "](../native-reference.md#" + fragment)
        self.assertEqual(rebase_fragments(original, "../native-reference.md"), expected)

    def test_multiline_code_span_and_unclosed_fence(self):
        raw = "\x60\x60sample\n[code](#literal)\x60\x60\n[link](#real)\n\x60\x60\x60\n[code](#literal)"
        self.assertEqual(rebase_fragments(raw, "full.md"), raw.replace("](#real)", "](full.md#real)"))

    def test_upstream_relative_links_use_the_captured_commit(self):
        sha = "a" * 40
        raw = "[architecture](../../../docs/architecture.md#units) [solver](../../solver/README.md)"
        expected = ("[architecture](https://github.com/mitcad/Mitcad/blob/" + sha
                    + "/docs/architecture.md#units) [solver](https://github.com/mitcad/Mitcad/blob/"
                    + sha + "/core/solver/README.md)")
        self.assertEqual(rebase_fragments(raw, "full.md", sha), expected)
        self.assertEqual(rebase_fragments(raw, "full.md"), raw)
        escape = "[outside](../../../../outside.md)"
        self.assertEqual(rebase_fragments(escape, "full.md", sha), escape)
        with self.assertRaises(ValueError):
            rebase_fragments(raw, "full.md", "main")
