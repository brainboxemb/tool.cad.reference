from pathlib import Path
import tempfile
import unittest

from cad_reference_pages.native_anchor_audit import audit


class NativeAnchorAuditTests(unittest.TestCase):
    def test_inherited_missing_fragments_are_reported_but_local_projection_errors_fail(self):
        with tempfile.TemporaryDirectory() as temp:
            site = Path(temp)
            for lane in ("", "dev/"):
                root = site / lane / "mitcad/1.0.0"
                (root / "commands").mkdir(parents=True)
                (root / "native-reference.html").write_text(
                    '<main id="content"><h2><span id="fillet"></span></h2>'
                    '<a href="#missing">native missing</a></main>')
                (root / "commands/add.html").write_text(
                    '<main id="content"><h2 id="schema">Schema</h2><a href="#schema">local</a>'
                    '<h2 data-hextra-search-id="native-reference-text">Native</h2>'
                    '<a class="subheading-anchor" href="#native-reference-text"></a>'
                    '<a href="../native-reference.html#fillet">known</a>'
                    '<a href="../native-reference.html#missing">unknown</a></main>')
            result = audit(site, "https://example.invalid/ref/")
            row = result["1.0.0"]
            self.assertEqual(row["excerpt_fragment_links"], 2)
            self.assertEqual(row["resolved_excerpt_fragment_links"], 1)
            self.assertEqual(row["unresolved_full_reference_fragments"], ["missing"])
            self.assertTrue(row["unresolved_excerpt_fragments"][0]["also_present_in_full_native_links"])
            self.assertEqual(result["dev/1.0.0"]["resolved_excerpt_fragments"], ["fillet"])
            page = site / "dev/mitcad/1.0.0/commands/add.html"
            page.write_text(page.read_text().replace("../native-reference.html#fillet", "#fillet"))
            with self.assertRaisesRegex(ValueError, "unre-based fragment"):
                audit(site, "https://example.invalid/ref/")
            page.write_text(page.read_text().replace('href="#fillet"', 'href="/ref/mitcad/1.0.0/native-reference.html#fillet"'))
            with self.assertRaisesRegex(ValueError, "escapes version/lane"):
                audit(site, "https://example.invalid/ref/")
