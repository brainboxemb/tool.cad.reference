"""Qualification of the uncompressed Pages payload report."""

from contextlib import redirect_stderr, redirect_stdout
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from cad_reference_pages.payload import measure_payload, report_payload, require_capacity


class PayloadTests(unittest.TestCase):
    def test_inventory_counts_files_and_bytes_by_lane_and_type(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            files = {
                "index.html": b"<p>main</p>",
                "solidcraft/commands.json": b"{}",
                "dev/index.html": b"<p>dev</p>",
                "dev/solidcraft/commands.json": b"{}",
                "dev/asset.css": b"body{}",
                ".nojekyll": b"",
                "BUILD_COMMIT.txt": b"a" * 40 + b"\n",
            }
            for name, content in files.items():
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(content)

            result = measure_payload(root)
            self.assertEqual(result["total_files"], len(files))
            self.assertEqual(
                result["total_bytes"], sum(len(data) for data in files.values())
            )
            self.assertEqual(
                result["lanes"]["main"]["html"], {"files": 1, "bytes": 11}
            )
            self.assertEqual(
                result["lanes"]["main"]["other"], {"files": 2, "bytes": 41}
            )
            self.assertEqual(
                result["lanes"]["dev"]["json"], {"files": 1, "bytes": 2}
            )
            self.assertEqual(
                result["lanes"]["dev"]["other"], {"files": 1, "bytes": 6}
            )
            self.assertFalse(result["over_limit"])
            for name, content in files.items():
                self.assertEqual((root / name).read_bytes(), content)

    def test_limit_is_advisory_and_inclusive(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.html").write_bytes(b"1234")
            with patch(
                "cad_reference_pages.payload.PUBLISHED_SITE_LIMIT_BYTES", 4
            ):
                self.assertFalse(measure_payload(root)["over_limit"])
                (root / "index.html").write_bytes(b"12345")
                stdout, stderr = io.StringIO(), io.StringIO()
                with redirect_stdout(stdout), redirect_stderr(stderr):
                    result = report_payload(root)
                self.assertTrue(result["over_limit"])
                self.assertIn('"total_bytes": 5', stdout.getvalue())
                self.assertIn("WARNING:", stderr.getvalue())

    def test_missing_directory_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                measure_payload(Path(directory) / "missing")

    def test_publication_guard_refuses_oversized_site(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "index.html").write_bytes(b"1234")
            with patch("cad_reference_pages.payload.PUBLISHED_SITE_LIMIT_BYTES", 4):
                with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                    self.assertFalse(require_capacity(root)["over_limit"])
                    (root / "index.html").write_bytes(b"12345")
                    with self.assertRaisesRegex(RuntimeError, "refusing publication"):
                        require_capacity(root)
