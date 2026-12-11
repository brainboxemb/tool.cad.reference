import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from cad_reference_pages.document_packs import pack_documents, verify_packs


class DocumentPackTests(unittest.TestCase):
    def test_roundtrip_and_corruption(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            objects = root / "objects"
            objects.mkdir()
            for raw in (b"hello", "é 日本語".encode(), b"x" * 100, b"other"):
                name = hashlib.sha256(raw).hexdigest()
                (objects / (name + ".md")).write_bytes(raw)
            packed = root / "packs"
            stats = pack_documents(objects, packed, limit=16)
            self.assertEqual(stats["documents"], 4)
            self.assertGreaterEqual(stats["packs"], 1)
            self.assertEqual(stats["max_pack_bytes"], 100)
            self.assertEqual(stats["largest_document_bytes"], 100)
            self.assertEqual(stats["oversized_packs"], 1)
            verify_packs(objects, packed)
            path = next(packed.glob("*.txt"))
            path.write_bytes(b"corrupt")
            with self.assertRaises(ValueError):
                verify_packs(objects, packed)

    def test_small_documents_with_same_prefix_share_pack(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            objects = root / "objects"
            objects.mkdir()
            groups = {}
            for i in range(1000):
                raw = str(i).encode()
                key = hashlib.sha256(raw).hexdigest()
                group = groups.setdefault(key[:2], [])
                group.append((key, raw))
                if len(group) == 2:
                    break
            for key, raw in group:
                (objects / (key + ".md")).write_bytes(raw)
            stats = pack_documents(objects, root / "packs", limit=64)
            self.assertEqual(stats["packs"], 1)
            self.assertEqual(stats["indexes"], 1)
            self.assertEqual(stats["documents"], 2)

    def test_rejects_mismatched_hash(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            objects = root / "objects"
            objects.mkdir()
            (objects / ("0" * 64 + ".md")).write_bytes(b"wrong")
            with self.assertRaises(ValueError):
                pack_documents(objects, root / "packs")
