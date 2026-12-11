import json
from pathlib import Path
import tempfile
import unittest

from cad_reference_pages.native_store import build_native_store, native_routes, verify_native_store
from cad_reference_pages.theme import FORMAT


class NativeStoreTests(unittest.TestCase):
    def test_deduplicates_across_versions_and_lanes_but_keeps_distinct_data(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            build, out = root / "build", root / "store"
            for lane, sha in (("main", "a" * 40), ("dev", "b" * 40)):
                scope = build / lane
                scope.mkdir(parents=True)
                (scope / "REFERENCE_FORMAT.json").write_text(json.dumps(FORMAT))
                (scope / "SOURCE_COMMIT.txt").write_text(sha)
                for version in ("1.0.0", "1.1.0"):
                    path = scope / "solidcraft" / version / "commands/solid.box.json"
                    path.parent.mkdir(parents=True)
                    path.write_bytes(b'{"x":2}\n' if lane == "dev" and version == "1.1.0" else b'{"x":1}\n')
            result = build_native_store(build, out)
            self.assertEqual(result["original_native_files"], 4)
            self.assertEqual(result["unique_objects"], 2)
            self.assertEqual(json.loads((out / "_native-index.json").read_text())["object_root"], "./")
            self.assertEqual(json.loads((out / "dev/_native-index.json").read_text())["object_root"], "../")
            main = json.loads((out / "_native-manifests/solidcraft/1.1.0.json").read_text())
            dev = json.loads((out / "dev/_native-manifests/solidcraft/1.1.0.json").read_text())
            self.assertNotEqual(main["files"]["commands/solid.box.json"], dev["files"]["commands/solid.box.json"])
            self.assertEqual(native_routes(out)["solidcraft/1.1.0/commands/solid.box.json"],
                             main["files"]["commands/solid.box.json"]["object"])
            self.assertEqual(native_routes(out / "dev")["solidcraft/1.1.0/commands/solid.box.json"],
                             dev["files"]["commands/solid.box.json"]["object"])
            record = dev["files"]["commands/solid.box.json"]
            (out / record["object"]).write_bytes(b"corrupted")
            with self.assertRaisesRegex(ValueError, "Native object bytes changed"):
                verify_native_store(build / "dev", out, out / "dev")
