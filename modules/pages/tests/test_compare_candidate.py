from pathlib import Path
import tempfile
import unittest

from cad_reference_pages.compare_candidate import compare


class CandidateComparisonTests(unittest.TestCase):
    def test_candidate_size_and_count(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            old, new = root / "old", root / "new"
            old.mkdir()
            new.mkdir()
            (old / "a.html").write_bytes(b"x" * 100)
            (new / "a.html").write_bytes(b"x" * 20)
            (new / "b.json").write_bytes(b"{}")
            result = compare(old, new)
            self.assertEqual(result["saved_bytes"], 78)
            self.assertEqual(result["file_count_delta"], 1)
            with self.assertRaises(ValueError):
                compare(new, old)

    def test_missing_html_route_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            old, new = root / "old", root / "new"
            old.mkdir()
            new.mkdir()
            (old / "a.html").write_bytes(b"x" * 100)
            (new / "b.html").write_bytes(b"x")
            with self.assertRaisesRegex(ValueError, "Missing original HTML routes"):
                compare(old, new)

    def test_native_compatibility_is_explicit(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            old, new = root / "old", root / "new"
            for site in (old, new):
                for lane in ("", "dev"):
                    scope = site / lane
                    scope.mkdir(parents=True, exist_ok=True)
                    for name in ("index.json", "README.md", "REFERENCE_FORMAT.json", "SOURCE_COMMIT.txt"):
                        (scope / name).write_bytes(b"evidence")
                    native = scope / "solidcraft/1.0.0/commands/solid.box.json"
                    native.parent.mkdir(parents=True)
                    native.write_bytes(b"{}")
                    (scope / "index.html").write_bytes(b"x" * (100 if site == old else 10))
            self.assertEqual(compare(old, new, preserve_native=True)["original_native_files_verified"], 10)
            (new / "dev/solidcraft/1.0.0/commands/solid.box.json").write_bytes(b"{ }")
            with self.assertRaisesRegex(ValueError, "Original native bytes changed"):
                compare(old, new, preserve_native=True)
            self.assertEqual(compare(old, new)["original_native_files_verified"], 0)
