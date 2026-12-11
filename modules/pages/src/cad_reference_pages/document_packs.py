"""Pack shared Markdown objects into bounded, immutable, verifiable byte bundles."""
import hashlib
import json
from pathlib import Path


PACK_TARGET = 256 * 1024


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def pack_documents(objects, target, *, limit=PACK_TARGET):
    """Produce digest-prefix indexes and concatenated UTF-8 bytes.

    A single document larger than the target gets its own pack. No decoding,
    reformatting or compression is needed to reconstruct any document.
    """
    if type(limit) is not int or limit <= 0:
        raise ValueError("Invalid pack target")
    if target.exists() and any(target.iterdir()):
        raise ValueError("Document pack output must be empty")
    target.mkdir(parents=True, exist_ok=True)
    groups = {}
    for path in sorted(objects.iterdir()):
        if not path.is_file() or path.suffix != ".md" or len(path.stem) != 64:
            raise ValueError(f"Unexpected document object: {path}")
        groups.setdefault(path.stem[:2], []).append(path)
    count = 0
    largest_document = 0
    for prefix, paths in sorted(groups.items()):
        index, pending, payload = {}, [], bytearray()

        def flush():
            nonlocal count
            if not pending:
                return
            raw = bytes(payload)
            name = digest(raw) + ".txt"
            dest = target / name
            if dest.exists() and dest.read_bytes() != raw:
                raise ValueError("Pack digest collision")
            dest.write_bytes(raw)
            for key, offset, length in pending:
                index[key] = [name, offset, length]
            pending.clear()
            payload.clear()
            count += 1

        for path in paths:
            raw = path.read_bytes()
            if not raw or digest(raw) != path.stem:
                raise ValueError(f"Document digest mismatch: {path}")
            largest_document = max(largest_document, len(raw))
            if pending and len(payload) + len(raw) > limit:
                flush()
            pending.append((path.stem, len(payload), len(raw)))
            payload.extend(raw)
        flush()
        (target / (prefix + ".json")).write_text(json.dumps(index, sort_keys=True,
            separators=(",", ":")) + "\n", encoding="utf-8")
    verify_packs(objects, target)
    pack_sizes = [path.stat().st_size for path in target.glob("*.txt")]
    index_sizes = [path.stat().st_size for path in target.glob("*.json")]
    if max(pack_sizes, default=0) > max(limit, largest_document):
        raise ValueError("Document pack exceeded its size bound")
    return {"documents": sum(map(len, groups.values())), "packs": count,
            "indexes": len(groups), "bytes": sum(pack_sizes) + sum(index_sizes),
            "target_bytes": limit, "max_pack_bytes": max(pack_sizes, default=0),
            "max_index_bytes": max(index_sizes, default=0),
            "oversized_packs": sum(size > limit for size in pack_sizes),
            "largest_document_bytes": largest_document}


def verify_packs(objects, target):
    """Verify every indexed document against its exact original bytes."""
    expected = {p.stem: p for p in objects.glob("*.md")}
    used = set()
    for path in sorted(target.glob("*.json")):
        index = json.loads(path.read_text(encoding="utf-8"))
        cache = {}
        for key, (name, offset, length) in index.items():
            source = expected.pop(key, None)
            if source is None or key[:2] != path.stem:
                raise ValueError("Unexpected packed document")
            if name not in cache:
                pack = target / name
                if pack.parent != target or pack.suffix != ".txt":
                    raise ValueError("Invalid pack path")
                raw = pack.read_bytes()
                if digest(raw) != pack.stem:
                    raise ValueError("Pack digest mismatch")
                cache[name] = raw
                used.add(name)
            raw = cache[name]
            if type(offset) is not int or type(length) is not int or offset < 0 or length <= 0 or offset + length > len(raw):
                raise ValueError("Invalid packed document range")
            if raw[offset:offset + length] != source.read_bytes():
                raise ValueError("Packed document bytes changed")
    if expected or used != {p.name for p in target.glob("*.txt")}:
        raise ValueError("Incomplete packed document coverage")
