"""Exercise orchestration separately from backend capture implementations."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from cad_reference import candidate

SHA = "a" * 40
IMAGE = "ghcr.io/brainboxemb/cad-solidcraft@sha256:" + "b" * 64


class CandidateTests(unittest.TestCase):
    def test_digest_resolution(self):
        with patch.object(candidate.subprocess, "run") as pull, patch.object(candidate.subprocess, "check_output", return_value=json.dumps([IMAGE])):
            self.assertEqual(candidate.pinned_image("solidcraft", "v0.3.8"),
                             ("ghcr.io/brainboxemb/cad-solidcraft:v0.3.8", IMAGE))
            pull.assert_called_once()
        with patch.object(candidate.subprocess, "run"), patch.object(candidate.subprocess, "check_output", return_value="[]"):
            with self.assertRaises(RuntimeError):
                candidate.pinned_image("solidcraft", "v0.3.8")

    def test_validation_precedes_docker(self):
        with patch.object(candidate, "pinned_image") as resolve:
            for backend, version, release, sha in (
                ("unknown", "0.50.0", "v0.3.8", SHA),
                ("solidcraft", "../bad", "v0.3.8", SHA),
                ("solidcraft", "0.50.0", "latest", SHA),
                ("solidcraft", "0.50.0", "v0.3.8", "a"),
            ):
                with self.assertRaises(ValueError):
                    candidate.capture(backend, version, release, sha, Path("build/candidate"))
            with self.assertRaises(ValueError):
                candidate.capture("solidcraft", "0.50.0", "v0.3.8", SHA, Path("reference/new"))
            resolve.assert_not_called()

    def test_solidcraft_staging_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "out"
            def registry(**kwargs):
                kwargs["out"].mkdir(parents=True)
            with patch.object(candidate, "pinned_image", return_value=("tag", IMAGE)), \
                 patch.object(candidate, "capture_snapshot", side_effect=registry) as first, \
                 patch.object(candidate, "verify_snapshot") as second, \
                 patch.object(candidate, "capture_describe") as describe, \
                 patch.object(candidate, "load_registry", return_value={}), \
                 patch.object(candidate, "load_complete"):
                result = candidate.capture("solidcraft", "0.50.0", "v0.3.8", SHA, out)
                self.assertEqual(result["runtime_image"], IMAGE)
                self.assertTrue((out / result["snapshot"]).is_dir())
                self.assertTrue((out / "CANDIDATE.json").is_file())
                self.assertEqual(first.call_args.kwargs["image"], IMAGE)
                self.assertEqual(second.call_args.kwargs["image"], IMAGE)
                self.assertEqual(describe.call_args.args[1], IMAGE)
                with self.assertRaises(FileExistsError):
                    candidate.capture("solidcraft", "0.50.0", "v0.3.8", SHA, out)

    def test_failed_mitcad_capture_never_exposes_candidate(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "out"
            def native(image, version, upstream, target):
                target.mkdir(parents=True)
                (target / "partial.json").write_text("{}")
            with patch.object(candidate, "pinned_image", return_value=("tag", "digest")), \
                 patch.object(candidate, "capture_mitcad", side_effect=native), \
                 patch.object(candidate, "validate_snapshot", side_effect=ValueError("incomplete")):
                with self.assertRaises(ValueError):
                    candidate.capture("mitcad", "0.70.0", "v0.3.8", SHA, out)
            self.assertFalse(out.exists())
            self.assertEqual(list(Path(temp).iterdir()), [])

    def test_verify_recapture_allows_digest_provenance_only(self):
        with tempfile.TemporaryDirectory() as temp:
            accepted = Path(temp) / "accepted"
            actual = Path(temp) / "candidate"
            for root, image in ((accepted, "tag"), (actual, IMAGE)):
                (root / "describe").mkdir(parents=True)
                (root / "commands.json").write_text("[]")
                (root / "describe" / "solid.box.json").write_text("{}")
                (root / "DESCRIBE_SOURCE.json").write_text(json.dumps({
                    "runtime_image": image, "command_count": 1,
                }))
            self.assertEqual(candidate.verify_recapture(actual, accepted, "solidcraft"), 2)
            (actual / "describe" / "solid.box.json").write_text('{"different": true}')
            with self.assertRaisesRegex(ValueError, "Native recapture differs"):
                candidate.verify_recapture(actual, accepted, "solidcraft")
            (actual / "describe" / "solid.box.json").unlink()
            with self.assertRaisesRegex(ValueError, "coverage differs"):
                candidate.verify_recapture(actual, accepted, "solidcraft")
