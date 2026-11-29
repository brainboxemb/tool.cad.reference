import json
from pathlib import Path
import tempfile
import unittest

from cad_reference_pages.assemble import assemble


class PagesTests(unittest.TestCase):
    def test_two_scopes_one_site(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            build, out = root / "build", root / "site"
            for lane, sha in (("main", "a" * 40), ("dev", "b" * 40)):
                scope = build / lane
                version = scope / "solidcraft/1.0.0"
                (version / "commands").mkdir(parents=True)
                (scope / "index.json").write_text(json.dumps({"solidcraft": [{"version": "1.0.0", "registry": True}]}))
                (scope / "SOURCE_COMMIT.txt").write_text(sha)
                (version / "index.json").write_text('["solid.box"]')
                (version / "commands/solid.box.json").write_text(json.dumps({"id": "solid.box", "label": lane, "params": "<x>"}))
            assemble(build, out)
            self.assertTrue((out / ".nojekyll").exists())
            for path, lane in ((out, "main"), (out / "dev", "dev")):
                html = (path / "solidcraft/1.0.0/index.html").read_text()
                self.assertIn(f"<td>{lane}</td>", html)
                self.assertIn("&lt;x&gt;", html)
                self.assertTrue((path / "solidcraft/1.0.0/commands/solid.box.json").is_file())
            self.assertIn('href="dev/"', (out / "index.html").read_text())
            self.assertIn('href="../"', (out / "dev/index.html").read_text())
    def test_missing_scope_fails_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            with self.assertRaises(ValueError):
                assemble(root, root / "site")
