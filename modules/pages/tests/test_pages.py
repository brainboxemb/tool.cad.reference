import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from cad_reference_pages.assemble import assemble, extract_template, source_sha
from cad_reference_pages.theme import FORMAT
from cad_reference_publication.publish import git


def format_at(path):
    path.mkdir(parents=True, exist_ok=True)
    (path / "REFERENCE_FORMAT.json").write_text(json.dumps(FORMAT))


class PagesTests(unittest.TestCase):
    def test_two_scopes_use_distinct_templates(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            build, out = root / "build", root / "public"
            main, dev = root / "main-theme", root / "dev-theme"
            for path in (main, dev):
                format_at(path)
            for lane, sha in (("main","a"*40),("dev","b"*40)):
                scope = build / lane
                format_at(scope)
                (scope / "SOURCE_COMMIT.txt").write_text(sha)
            def render(source, dest, template, url):
                dest.mkdir(parents=True, exist_ok=True)
            with patch("cad_reference_pages.assemble.theme_scope", side_effect=render) as renderer:
                assemble(build, out, theme=main, dev_theme=dev, base_url="https://example.invalid/ref/")
                self.assertEqual([x.args for x in renderer.call_args_list], [
                    (build/"main",out,main,"https://example.invalid/ref/"),
                    (build/"dev",out/"dev",dev,"https://example.invalid/ref/dev/")])
            self.assertTrue((out / ".nojekyll").is_file())
            (build / "dev/REFERENCE_FORMAT.json").unlink()
            with patch("cad_reference_pages.assemble.theme_scope") as renderer:
                with self.assertRaises(ValueError):
                    assemble(build, root/"invalid", theme=main, dev_theme=dev, base_url="https://example.invalid/ref/")
                renderer.assert_not_called()

    def test_source_pinned_template(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            remote = root / "remote"
            remote.mkdir()
            git(remote,"init","-b","main")
            git(remote,"config","user.name","Test")
            git(remote,"config","user.email","test@example.invalid")
            format_at(remote/"site")
            (remote/"site/marker.txt").write_text("first")
            git(remote,"add",".")
            git(remote,"commit","-m","first")
            first = git(remote,"rev-parse","HEAD")
            (remote/"site/marker.txt").write_text("second")
            git(remote,"commit","-am","second")
            repo = root/"repo"
            git(root,"clone",str(remote),str(repo))
            scope = root/"scope"
            scope.mkdir()
            (scope/"SOURCE_COMMIT.txt").write_text(first)
            template = extract_template(repo,scope,root/"extract")
            self.assertEqual((template/"marker.txt").read_text(),"first")
            self.assertEqual(source_sha(scope),first)
