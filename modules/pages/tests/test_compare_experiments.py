import unittest

from cad_reference_pages.compare_experiments import CodeBlocks


class ExperimentTests(unittest.TestCase):
    def test_code_text_ignores_markup_but_preserves_source(self):
        rich = CodeBlocks()
        rich.feed('<code>outside</code><pre><code><span>{\n</span><span>  "&lt;": "&amp;"\n</span><span>}</span>\n</code></pre>')
        plain = CodeBlocks()
        plain.feed('<pre><code>{\n  "&lt;": "&amp;"\n}</code></pre>')
        self.assertEqual(rich.blocks, ['{\n  "<": "&"\n}'])
        self.assertEqual(rich.blocks, plain.blocks)
        self.assertEqual(rich.spans, 3)
        self.assertEqual(plain.spans, 0)
