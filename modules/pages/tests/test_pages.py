import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from cad_reference_pages.assemble import assemble, assemble_shared_candidate, extract_template, publish_pages, source_sha
from cad_reference_pages.theme import FORMAT
from cad_reference_publication.publish import git, publish, remote_sha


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

    def test_shared_candidate_rejects_mixed_templates_and_pins_fallback(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            main, dev = root / "main", root / "dev"
            for template in (main, dev):
                format_at(template)
            (main / "PAGES_RENDERER.txt").write_text("packed-hextra-v1\n")
            build, out = root / "build", root / "public"
            commit = "a" * 40
            options = {"base_url": "https://example.invalid/ref/", "parser": root / "parser.mjs",
                       "license_file": root / "LICENSE", "repository": "example/reference"}
            with patch("cad_reference_pages.assemble.git", side_effect=[commit, ""]), \
                 patch("cad_reference_pages.assemble.remote_sha", return_value=commit), \
                 patch("cad_reference_pages.assemble.extract_template", side_effect=[main, dev]), \
                 patch("cad_reference_pages.assemble.build_shared_viewer") as renderer:
                with self.assertRaisesRegex(RuntimeError, "compatible source-pinned dev"):
                    assemble_shared_candidate(root, build, out, **options)
                renderer.assert_not_called()
            self.assertFalse(out.exists())
            (dev / "PAGES_RENDERER.txt").write_text("packed-hextra-v1\n")
            def render(build, out, **kwargs):
                out.mkdir()
                (out / "index.html").write_text("candidate")
            with patch("cad_reference_pages.assemble.git", side_effect=[commit, ""]), \
                 patch("cad_reference_pages.assemble.remote_sha", return_value=commit), \
                 patch("cad_reference_pages.assemble.extract_template", side_effect=[main, dev]), \
                 patch("cad_reference_pages.assemble.build_shared_viewer", side_effect=render) as renderer:
                self.assertEqual(assemble_shared_candidate(root, build, out, **options), commit)
                self.assertEqual(renderer.call_args.kwargs["fallback_base"],
                                 "https://github.com/example/reference/blob/" + commit)
                self.assertTrue(renderer.call_args.kwargs["packed"])
                self.assertTrue(renderer.call_args.kwargs["defer_native"])
                self.assertEqual(renderer.call_args.kwargs["template"], main)
                self.assertEqual(renderer.call_args.kwargs["dev_template"], dev)
            self.assertEqual((out / "BUILD_COMMIT.txt").read_text(), commit + "\n")

    def test_shared_candidate_rejects_dirty_checkout(self):
        root = Path("unused")
        commit = "a" * 40
        with patch("cad_reference_pages.assemble.git", side_effect=[commit, " M main/index.json"]), \
             patch("cad_reference_pages.assemble.remote_sha", return_value=commit), \
             patch("cad_reference_pages.assemble.extract_template") as extract:
            with self.assertRaisesRegex(RuntimeError, "Build checkout is dirty"):
                assemble_shared_candidate(root, root / "build", root / "out",
                                          base_url="https://example.invalid/ref/", parser=root / "parser",
                                          license_file=root / "LICENSE", repository="example/reference")
            extract.assert_not_called()

    def test_shared_publication_writes_only_after_candidate_and_freshness(self):
        root = Path("unused")
        commit = "a" * 40
        options = {"base_url": "https://example.invalid/ref/", "shared": True,
                   "parser": root / "parser", "license_file": root / "LICENSE",
                   "repository": "example/reference"}
        with patch("cad_reference_pages.assemble.assemble_shared_candidate", side_effect=RuntimeError("capacity")), \
             patch("cad_reference_pages.assemble.output_tree") as tree:
            with self.assertRaisesRegex(RuntimeError, "capacity"):
                publish_pages(root, root / "build", root / "out", **options)
            tree.assert_not_called()
        with patch("cad_reference_pages.assemble.assemble_shared_candidate", return_value=commit), \
             patch("cad_reference_pages.assemble.output_tree", return_value="tree"), \
             patch("cad_reference_pages.assemble.fetch_parent", return_value="old"), \
             patch("cad_reference_pages.assemble.remote_sha", return_value="advanced"), \
             patch("cad_reference_pages.assemble.publish_tree") as write:
            with self.assertRaisesRegex(RuntimeError, "Build advanced"):
                publish_pages(root, root / "build", root / "out", **options)
            write.assert_not_called()
        with patch("cad_reference_pages.assemble.assemble_shared_candidate", return_value=commit), \
             patch("cad_reference_pages.assemble.output_tree", return_value="tree"), \
             patch("cad_reference_pages.assemble.fetch_parent", return_value="old"), \
             patch("cad_reference_pages.assemble.remote_sha", return_value=commit), \
             patch("cad_reference_pages.assemble.publish_tree", return_value="published") as write:
            self.assertEqual(publish_pages(root, root / "build", root / "out", **options), "published")
            self.assertEqual(write.call_args.args, (root, "gh-pages", "tree", "old", "Pages from build " + commit))

    def test_legacy_static_publication_is_not_available(self):
        root = Path("unused")
        with patch("cad_reference_pages.assemble.output_tree") as tree:
            with self.assertRaisesRegex(ValueError, "compatible shared renderer"):
                publish_pages(root, root / "build", root / "out", base_url="https://example.invalid/ref/")
            tree.assert_not_called()

    def test_source_pinned_publication_in_disposable_git_repository(self):
        """Use real Git scopes/refs; only the expensive Hugo renderer is replaced."""
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            remote, repo, scope = root / "remote", root / "repo", root / "scope"
            for path in (remote, repo, scope):
                path.mkdir()
            git(remote, "init", "--bare")
            git(repo, "init", "-b", "main")
            git(repo, "config", "user.name", "Test")
            git(repo, "config", "user.email", "test@example.invalid")
            format_at(repo / "site")
            (repo / "site/PAGES_RENDERER.txt").write_text("packed-hextra-v1\n")
            (repo / "site/marker.txt").write_text("stable")
            git(repo, "add", ".")
            git(repo, "commit", "-m", "stable template")
            main = git(repo, "rev-parse", "HEAD")
            git(repo, "branch", "dev")
            git(repo, "remote", "add", "origin", str(remote))
            git(repo, "push", "origin", "main", "dev")
            format_at(scope)
            (scope / "README.md").write_text("generated reference")
            (scope / "index.json").write_text("{}")
            publish(repo, scope, "main")
            git(repo, "switch", "dev")
            (repo / "site/marker.txt").write_text("development")
            git(repo, "commit", "-am", "development template")
            dev = git(repo, "rev-parse", "HEAD")
            git(repo, "push", "origin", "dev")
            build_commit = publish(repo, scope, "dev")
            build = root / "build"
            git(root, "clone", "--branch", "build", "--single-branch", str(remote), str(build))
            self.assertEqual(source_sha(build / "main"), main)
            self.assertEqual(source_sha(build / "dev"), dev)
            out = root / "site-output"
            options = {"base_url": "https://example.invalid/ref/", "shared": True,
                       "parser": root / "parser", "license_file": root / "LICENSE",
                       "repository": "example/reference"}
            def render(source, dest, **kwargs):
                self.assertEqual(source, build)
                self.assertEqual((kwargs["template"] / "marker.txt").read_text(), "stable")
                self.assertEqual((kwargs["dev_template"] / "marker.txt").read_text(), "development")
                self.assertEqual(kwargs["fallback_base"],
                                 "https://github.com/example/reference/blob/" + build_commit)
                dest.mkdir()
                (dest / "index.html").write_text("fixture stable")
                (dest / "dev").mkdir()
                (dest / "dev/index.html").write_text("fixture development")
            with patch("cad_reference_pages.assemble.build_shared_viewer", side_effect=render):
                revision = publish_pages(repo, build, out, **options)
            self.assertEqual(remote_sha(repo, "gh-pages"), revision)
            self.assertEqual(git(remote, "show", revision + ":BUILD_COMMIT.txt"), build_commit)
            self.assertEqual(git(remote, "show", revision + ":dev/index.html"), "fixture development")
            (build / "main/index.json").write_text('{"dirty":true}')
            with patch("cad_reference_pages.assemble.build_shared_viewer") as renderer:
                with self.assertRaisesRegex(RuntimeError, "Build checkout is dirty"):
                    publish_pages(repo, build, root / "dirty-output", **options)
                renderer.assert_not_called()
            self.assertEqual(remote_sha(repo, "gh-pages"), revision)
            self.assertEqual(remote_sha(repo, "main"), main)
            self.assertEqual(remote_sha(repo, "dev"), dev)
