import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from cad_reference_pages.shared_viewer import native_reference_document, prepare_shared_scope, shell_route
from cad_reference_pages.theme import FORMAT


class SharedViewerTests(unittest.TestCase):
    def test_shell_shared_by_context_and_static_catalog_preserved(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source, stage = root / "main", root / "stage"
            (source / "content").mkdir(parents=True)
            (source / "data").mkdir()
            (source / "REFERENCE_FORMAT.json").write_text(json.dumps(FORMAT))
            (source / "SOURCE_COMMIT.txt").write_text("a" * 40)
            (source / "index.json").write_bytes(b"{}\n")
            home = source / "content/_index.md"
            home.write_text('{"url":"/","title":"Home","type":"reference"}\n\nHome')
            for name in ("solid.box", "solid.sphere"):
                path = source / "content/solidcraft/0.61.0/commands" / (name + ".md")
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(json.dumps({
                    "url": "/solidcraft/0.61.0/commands/" + name + ".html",
                    "title": name, "type": "reference", "referenceBackend": "solidcraft",
                    "referenceVersion": "0.61.0", "referenceKind": "command",
                    "referenceCategory": "solid" if name == "solid.box" else "other"
                }) + "\n\n# " + name)
            expected, dynamic, shells = prepare_shared_scope(
                source, stage, root / "objects", asset_root="/ref/", scope_root="/ref/")
            self.assertEqual(len(expected), 3)
            self.assertEqual(len(dynamic), 2)
            self.assertEqual(len(shells), 1)
            self.assertEqual((stage / "content/_index.md").read_bytes(), home.read_bytes())
            self.assertEqual((stage / "static/index.json").read_bytes(), b"{}\n")
            shell = "_viewer/solidcraft/0.61.0/command/"
            self.assertIn(shell, shells)
            stub = json.loads((stage / "content/solidcraft/0.61.0/commands/solid.box.md").read_text())
            self.assertTrue(stub["pilotShellUrl"].startswith("/ref/" + shell + "?object="))
            self.assertEqual(stub["type"], "pilot-entry")
            self.assertEqual(len(shells[shell]["pilotDocuments"]), 2)
            self.assertIn(stub["pilotObject"].rsplit("/", 1)[-1][:-3], shells[shell]["pilotDocuments"])
            self.assertEqual(shells[shell]["pilotDocumentRoot"], "/ref/_documents/")
            _, _, dev_shells = prepare_shared_scope(source, root / "dev-stage", root / "objects",
                                                   asset_root="/ref/", scope_root="/ref/dev/")
            self.assertEqual(dev_shells[shell]["pilotAssetRoot"], "/ref/dev/_pilot/")
            self.assertEqual(dev_shells[shell]["pilotDocumentRoot"], "/ref/_documents/")
            self.assertEqual(dev_shells[shell]["pilotDocuments"], shells[shell]["pilotDocuments"])
            fallback = "https://github.com/example/reference/blob/" + "f" * 40
            _, _, packed_shells = prepare_shared_scope(
                source, root / "packed-stage", root / "objects",
                asset_root="/ref/", scope_root="/ref/dev/", packed=True, fallback_base=fallback)
            packed_stub = json.loads((root / "packed-stage/content/solidcraft/0.61.0/commands/solid.box.md").read_text())
            self.assertEqual(packed_stub["pilotObject"], stub["pilotObject"].rsplit("/", 1)[-1][:-3])
            self.assertEqual(packed_shells[shell]["pilotDocumentRoot"], "/ref/_packs/")
            self.assertEqual(packed_stub["pilotFallback"], fallback + "/dev/content/solidcraft/0.61.0/commands/solid.box.md")
            native = source / "solidcraft/0.61.0/commands/solid.box.json"
            native.parent.mkdir(parents=True)
            native.write_bytes(b"{}")
            manifest_stage = root / "manifest-stage"
            _, _, manifest_shells = prepare_shared_scope(
                source, manifest_stage, root / "objects", asset_root="/ref/", scope_root="/ref/dev/",
                packed=True, manifest_routes={"solidcraft/0.61.0/commands/solid.box.json": "_native/objects/example.json"})
            self.assertFalse((manifest_stage / "static/solidcraft").exists())
            self.assertEqual(json.loads((manifest_stage / "data/native_routes.json").read_text()),
                             {"solidcraft/0.61.0/commands/solid.box.json": "/ref/_native/objects/example.json"})
            self.assertEqual(manifest_shells[shell]["pilotNativeRoot"], "/ref/")
            self.assertEqual(native.read_bytes(), b"{}")
            changed = source / "content/solidcraft/0.61.0/commands/solid.box.md"
            changed.write_text(changed.read_text() + "\n\nDEV-only note.")
            _, _, distinct_shells = prepare_shared_scope(
                source, root / "distinct-stage", root / "objects",
                asset_root="/ref/", scope_root="/ref/dev/", packed=True)
            stable = set(shells[shell]["pilotDocuments"])
            development = set(distinct_shells[shell]["pilotDocuments"])
            self.assertEqual(len(stable & development), 1)
            self.assertEqual(len(stable - development), 1)
            self.assertEqual(len(development - stable), 1)
            changed.write_text(changed.read_text().replace("/solidcraft/0.61.0/commands/solid.box.html",
                                                            "/invalid.html"))
            with self.assertRaisesRegex(ValueError, "Non-conventional pilot route"):
                prepare_shared_scope(source, root / "invalid-stage", root / "objects",
                                     asset_root="/ref/", scope_root="/ref/dev/")

    def test_unsafe_shell_context_rejected(self):
        with self.assertRaises(ValueError):
            shell_route({"referenceBackend": "..", "referenceVersion": "1",
                         "referenceKind": "command"})

    def test_native_reference_uses_existing_source_without_duplicate_body(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "mitcad/0.70.0/reference.md"
            source.parent.mkdir(parents=True)
            raw = b"# Native\n\n## Target\n\n" + b"x" * 10000 + b"\n"
            source.write_bytes(raw)
            front = {"referenceBackend": "mitcad", "referenceVersion": "0.70.0",
                     "referenceKind": "native-reference", "nativeReferenceSource": "mitcad/0.70.0/reference.md",
                     "url": "/mitcad/0.70.0/native-reference.html"}
            page = root / "page.md"
            page.write_bytes(json.dumps(front).encode() + b"\n\n" + raw)
            projected = native_reference_document(page, root, front)
            self.assertLess(len(projected), 500)
            self.assertEqual(json.loads(projected)["pilotReference"], {
                "source": "mitcad/0.70.0/reference.md", "bytes": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest()})
            self.assertEqual(source.read_bytes(), raw)
            page.write_bytes(page.read_bytes() + b"modified")
            with self.assertRaisesRegex(ValueError, "differs from captured source"):
                native_reference_document(page, root, front)
