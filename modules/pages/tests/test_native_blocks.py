import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from cad_reference_pages.native_blocks import compact_document, json_span, source_range


class NativeBlocksTests(unittest.TestCase):
    def test_exact_unicode_and_large_integer_ranges(self):
        raw = '{"π":"é","records":[{"x":1},{"x":900719925474099312345,"nested":{"a/b":"✓"}}]}\n'
        for pointer, expected in (([], raw.strip()), (["π"], '"é"'),
                                  (["records", 1, "x"], "900719925474099312345"),
                                  (["records", 1, "nested", "a/b"], '"✓"')):
            start, end = json_span(raw, pointer)
            self.assertEqual(raw[start:end], expected)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "native.json").write_text(raw, encoding="utf-8")
            selected = source_range(root, "native.json", ["records", 1, "x"], 900719925474099312345)
            data = (root / "native.json").read_bytes()
            excerpt = data[selected["offset"]:selected["offset"] + selected["length"]]
            self.assertEqual(excerpt, b"900719925474099312345")
            self.assertEqual(hashlib.sha256(excerpt).hexdigest(), selected["sha256"])
            with self.assertRaises(ValueError):
                source_range(root, "native.json", ["records", 1, "x"], 1)
            with self.assertRaises(ValueError):
                source_range(root, "../native.json", [], None)

    def test_compact_projection_preserves_build_document(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "native.json").write_text('{"value":{"description":"café"}}\n', encoding="utf-8")
            path = root / "content/command.md"
            path.parent.mkdir()
            fence = (chr(96) * 3 + 'json\n{"description":"café"}\n' + chr(96) * 3).encode("utf-8")
            prefix = "Préface\n\n".encode("utf-8")
            front = {"title": "Command", "url": "/command.html", "nativeBlocks": [{
                "offset": len(prefix), "length": len(fence),
                "sha256": hashlib.sha256(fence).hexdigest(),
                "source": "native.json", "pointer": ["value"]
            }]}
            raw = json.dumps(front).encode("utf-8") + b"\n\n" + prefix + fence + b"\n\nAfter\n"
            path.write_bytes(raw)
            compact, changed = compact_document(path, root)
            self.assertTrue(changed)
            self.assertEqual(path.read_bytes(), raw)
            metadata, end = json.JSONDecoder().raw_decode(compact.decode("utf-8"))
            self.assertNotIn("nativeBlocks", metadata)
            self.assertEqual(len(metadata["pilotNativeBlocks"]), 1)
            self.assertEqual(compact.decode("utf-8")[end:],
                             '\n\nPréface\n\n[Exact native JSON source](../native.json "cad-reference-native:0")\n\nAfter\n')
            front["nativeBlocks"][0]["sha256"] = "0" * 64
            path.write_bytes(json.dumps(front).encode("utf-8") + b"\n\n" + prefix + fence)
            with self.assertRaisesRegex(ValueError, "digest mismatch"):
                compact_document(path, root)
