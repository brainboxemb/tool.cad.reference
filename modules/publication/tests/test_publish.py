from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from cad_reference_publication import publish as publication
from cad_reference_publication.publish import git, publish


class PublishTests(unittest.TestCase):
    def test_both_orders_preserve_other_scope_and_stale_refusal(self):
        for order in (("dev", "main"), ("main", "dev")):
            with self.subTest(order=order), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                remote, repo, output = root / "remote", root / "source", root / "out"
                subprocess.run(["git", "init", "--bare", str(remote)], check=True, capture_output=True)
                subprocess.run(["git", "init", "-b", "dev", str(repo)], check=True, capture_output=True)
                git(repo, "config", "user.name", "Test")
                git(repo, "config", "user.email", "test@example.invalid")
                (repo / "source.txt").write_text("source")
                git(repo, "add", ".")
                git(repo, "commit", "-m", "source")
                git(repo, "branch", "main")
                git(repo, "remote", "add", "origin", str(remote))
                git(repo, "push", "origin", "dev", "main")
                source = git(repo, "rev-parse", "HEAD")
                output.mkdir()
                (output / "index.json").write_text("{}")
                commits = []
                for lane in order:
                    (output / "README.md").write_text(lane)
                    commits.append(publish(repo, output, lane))
                first, second = commits
                self.assertEqual(git(repo, "rev-parse", second + "^"), first)
                self.assertEqual(git(repo, "ls-tree", "--name-only", second), "dev\nmain")
                for lane in order:
                    self.assertEqual(git(repo, "show", f"{second}:{lane}/README.md"), lane)
                    self.assertEqual(git(repo, "show", f"{second}:{lane}/SOURCE_COMMIT.txt"), source)
                self.assertEqual(publish(repo, output, order[-1]), second)
                git(repo, "switch", "dev")
                (repo / "source.txt").write_text("new")
                git(repo, "commit", "-am", "change")
                with self.assertRaises(RuntimeError):
                    publish(repo, output, "dev")
                git(repo, "push", "origin", "dev")
                (output / "README.md").write_text("new dev")
                (output / "old.json").write_text("{}")
                third = publish(repo, output, "dev")
                self.assertEqual(git(repo, "show", f"{third}:main/README.md"), "main")
                (output / "old.json").unlink()
                fourth = publish(repo, output, "dev")
                self.assertNotIn("old.json", git(repo, "ls-tree", "--name-only", f"{fourth}:dev"))
                self.assertEqual(git(repo, "status", "--porcelain"), "")

    def test_retry_reapplies_scope_after_competing_push(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "index.json").write_text("{}")
            (root / "README.md").write_text("generated")
            def remote(repo, branch):
                return "source" if branch == "dev" else "new-parent"
            with patch.object(publication, "git", return_value="source"), patch.object(publication, "remote_sha", side_effect=remote), patch.object(publication, "output_tree", return_value="scope"), patch.object(publication, "fetch_parent", side_effect=["old-parent", "new-parent"]), patch.object(publication, "scope_tree", side_effect=["old-tree", "new-tree"]) as apply, patch.object(publication, "publish_tree", side_effect=[subprocess.CalledProcessError(1, "push"), "success"]):
                self.assertEqual(publish(root, root, "dev"), "success")
                self.assertEqual(apply.call_args_list[-1].args[1:], ("new-parent", "dev", "scope"))
