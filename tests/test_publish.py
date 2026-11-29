from pathlib import Path
import subprocess
import tempfile
import unittest

from cad_reference.publish import git, publish


class PublishTests(unittest.TestCase):
    def test_isolated_publication_and_stale_refusal(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            remote, repo, output = root / "remote", root / "source", root / "out"
            subprocess.run(["git", "init", "--bare", str(remote)], check=True, capture_output=True)
            subprocess.run(["git", "init", "-b", "dev", str(repo)], check=True, capture_output=True)
            git(repo, "config", "user.name", "Test")
            git(repo, "config", "user.email", "test@example.invalid")
            (repo / "source.txt").write_text("source")
            git(repo, "add", ".")
            git(repo, "commit", "-m", "source")
            git(repo, "remote", "add", "origin", str(remote))
            git(repo, "push", "origin", "dev")
            source = git(repo, "rev-parse", "HEAD")
            output.mkdir()
            (output / "README.md").write_text("generated")
            (output / "index.json").write_text("{}")
            first = publish(repo, output, "dev")
            self.assertEqual(git(repo, "rev-parse", "HEAD"), source)
            self.assertEqual(git(repo, "ls-tree", "--name-only", first), "README.md\nSOURCE_COMMIT.txt\nindex.json")
            self.assertEqual(publish(repo, output, "dev"), first)
            (repo / "source.txt").write_text("new")
            git(repo, "commit", "-am", "change")
            with self.assertRaises(RuntimeError):
                publish(repo, output, "dev")
            git(repo, "push", "origin", "dev")
            second = publish(repo, output, "dev")
            self.assertEqual(git(repo, "rev-parse", second + "^"), first)
            self.assertEqual(git(repo, "status", "--porcelain"), "")
