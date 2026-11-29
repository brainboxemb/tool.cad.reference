"""Check both classification and concurrent documentation edits with real Git repos."""
from pathlib import Path
import subprocess
import tempfile
import unittest

from cad_reference_publication.inputs import maintenance_path, inputs_changed
from cad_reference_publication.publish import git, publish


class InputTests(unittest.TestCase):
    def test_explicit_maintenance_paths(self):
        for path in (b"docs/plan.md", b"docs/handbook/a.md", b"README.md", b"AGENTS.md"):
            self.assertTrue(maintenance_path(path))
        for path in (b"site/content/guide.md", b"reference/solidcraft/README.md", b"modules/x/README.md", b"docs.txt", b" docs/plan.md", b".github/workflows/publication.yml"):
            self.assertFalse(maintenance_path(path))

    def test_docs_only_advance_and_real_input_rejection(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            remote, repo, writer, out = (root / name for name in ("remote", "source", "writer", "out"))
            git(root, "init", "--bare", str(remote))
            git(root, "init", "-b", "main", str(repo))
            git(repo, "config", "user.name", "Test")
            git(repo, "config", "user.email", "test@example.invalid")
            (repo / "source.txt").write_text("input")
            git(repo, "add", ".")
            git(repo, "commit", "-m", "source")
            git(repo, "remote", "add", "origin", str(remote))
            git(repo, "push", "origin", "main")
            source = git(repo, "rev-parse", "HEAD")
            git(root, "clone", "-b", "main", str(remote), str(writer))
            git(writer, "config", "user.name", "Test")
            git(writer, "config", "user.email", "test@example.invalid")
            (writer / "docs").mkdir()
            (writer / "docs/plan.md").write_text("new plan")
            git(writer, "add", ".")
            git(writer, "commit", "-m", "docs only")
            git(writer, "push", "origin", "main")
            out.mkdir()
            (out / "index.json").write_text("{}")
            (out / "README.md").write_text("generated")
            commit = publish(repo, out, "main")
            self.assertEqual(git(repo, "show", f"{commit}:main/SOURCE_COMMIT.txt"), source)
            self.assertFalse(inputs_changed(repo, source, git(writer, "rev-parse", "HEAD")))
            # Moving a build input into docs must still be a build change.
            git(writer, "mv", "source.txt", "docs/source.txt")
            git(writer, "commit", "-m", "remove input")
            git(writer, "push", "origin", "main")
            with self.assertRaises(RuntimeError):
                publish(repo, out, "main")
