from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from cad_reference_publication.dispatch import dispatch, pages_ready, SCOPE
from cad_reference_publication.publish import git, publish


class DispatchTests(unittest.TestCase):
    def test_mixed_source_generations_wait_for_both_published_scopes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            remote, repo, output = root / "remote", root / "repo", root / "out"
            remote.mkdir()
            repo.mkdir()
            output.mkdir()
            git(remote, "init", "--bare")
            git(repo, "init", "-b", "main")
            git(repo, "config", "user.name", "Test")
            git(repo, "config", "user.email", "test@example.invalid")
            (repo / "source.txt").write_text("old")
            git(repo, "add", ".")
            git(repo, "commit", "-m", "old")
            git(repo, "branch", "dev")
            git(repo, "remote", "add", "origin", str(remote))
            git(repo, "push", "origin", "main", "dev")
            (output / "index.json").write_text("{}")
            (output / "README.md").write_text("generated")
            publish(repo, output, "main")
            publish(repo, output, "dev")
            self.assertFalse(pages_ready(repo))
            git(repo, "switch", "dev")
            (repo / "site").mkdir()
            (repo / "site/PAGES_SCOPE.txt").write_text(SCOPE + "\n")
            (output / "PAGES_SCOPE.txt").write_text(SCOPE + "\n")
            git(repo, "add", ".")
            git(repo, "commit", "-m", "latest scope")
            git(repo, "push", "origin", "dev")
            publish(repo, output, "dev")
            self.assertFalse(pages_ready(repo))
            git(repo, "switch", "main")
            git(repo, "merge", "--ff-only", "dev")
            git(repo, "push", "origin", "main")
            self.assertFalse(pages_ready(repo))  # main source has moved, build is still old
            publish(repo, output, "main")
            self.assertTrue(pages_ready(repo))

    def test_dispatch_does_not_invoke_workflow_if_not_ready(self):
        with patch("cad_reference_publication.dispatch.pages_ready", return_value=False), \
             patch("cad_reference_publication.dispatch.subprocess.run") as run:
            self.assertFalse(dispatch(Path(".")))
            run.assert_not_called()
