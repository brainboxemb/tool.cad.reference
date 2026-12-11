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
