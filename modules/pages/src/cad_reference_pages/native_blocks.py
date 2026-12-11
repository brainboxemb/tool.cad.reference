"""Validate deferred JSON ranges without interpreting backend schema semantics."""
import hashlib
import json
from pathlib import Path
import posixpath
import re


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def json_span(text, pointer):
    """Return the exact character range of a JSON value selected by typed path components."""
    decoder = json.JSONDecoder()

    def space(index):
        while index < len(text) and text[index] in " \t\r\n":
            index += 1
        return index

    def expect(index, token):
        index = space(index)
        if index >= len(text) or text[index] != token:
            raise ValueError(f"Expected JSON delimiter {token!r} at {index}")
        return index + 1

    def locate(index, depth):
        index = space(index)
        if depth == len(pointer):
            _, end = decoder.raw_decode(text, index)
            return index, end
        part = pointer[depth]
        if type(part) is int and part >= 0:
            cursor = expect(index, "[")
            for _ in range(part):
                _, cursor = decoder.raw_decode(text, space(cursor))
                cursor = expect(cursor, ",")
            return locate(cursor, depth + 1)
        if isinstance(part, str):
            cursor = expect(index, "{")
            while True:
                key, cursor = decoder.raw_decode(text, space(cursor))
                if not isinstance(key, str):
                    raise ValueError("Invalid JSON object key")
                cursor = expect(cursor, ":")
                if key == part:
                    return locate(cursor, depth + 1)
                _, cursor = decoder.raw_decode(text, space(cursor))
                cursor = space(cursor)
                if cursor >= len(text) or text[cursor] == "}":
                    raise ValueError(f"JSON key not found: {part!r}")
                cursor = expect(cursor, ",")
        raise ValueError(f"Invalid JSON pointer component: {part!r}")

    if not isinstance(pointer, (list, tuple)):
        raise ValueError("JSON pointer must be a sequence")
    return locate(0, 0)


def source_range(root, source, pointer, expected):
    """Return a byte range of the original file, preserving number lexemes and Unicode."""
    if not isinstance(source, str) or not re.fullmatch(r"[A-Za-z0-9_./-]+\.json", source):
        raise ValueError(f"Invalid native source: {source!r}")
    relative = Path(source)
    if relative.is_absolute() or ".." in relative.parts or relative.as_posix() != source:
        raise ValueError(f"Unsafe native source: {source}")
    path = root / relative
    if not path.resolve().is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError(f"Missing or unsafe native source: {source}")
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    start, end = json_span(text, pointer)
    value = text[start:end]
    if canonical(json.loads(value)) != canonical(expected):
        raise ValueError(f"Deferred JSON does not match native source: {source} {pointer}")
    offset = len(text[:start].encode("utf-8"))
    payload = value.encode("utf-8")
    return {"offset": offset, "length": len(payload), "sha256": hashlib.sha256(payload).hexdigest()}


def compact_document(path, root):
    """Replace only explicit, verified JSON fences; leave the build Markdown untouched."""
    raw = path.read_bytes()
    text = raw.decode("utf-8")
    front, end = json.JSONDecoder().raw_decode(text)
    blocks = front.pop("nativeBlocks", [])
    if not blocks:
        return raw, False
    if not isinstance(blocks, list):
        raise ValueError("Invalid native block metadata")
    boundary = len(text[:end].encode("utf-8"))
    if raw[boundary:boundary + 2] != b"\n\n":
        raise ValueError("Unexpected Markdown front matter boundary")
    body = raw[boundary + 2:]
    parts, descriptors, cursor = [], [], 0
    for index, block in enumerate(blocks):
        start, length = block["offset"], block["length"]
        if type(start) is not int or type(length) is not int or start < cursor or length <= 0 or start + length > len(body):
            raise ValueError("Invalid native block range")
        fence = body[start:start + length]
        if hashlib.sha256(fence).hexdigest() != block["sha256"]:
            raise ValueError("Native Markdown fence digest mismatch")
        match = re.fullmatch(r"(\x60{3,})json\n(.*)\n\1", fence.decode("utf-8"), re.DOTALL)
        if not match:
            raise ValueError("Native block is not a JSON fence")
        source = block["source"]
        selected = source_range(root, source, block["pointer"], json.loads(match.group(2)))
        descriptors.append({"source": source, **selected})
        relative = posixpath.relpath(source, path.relative_to(root).parent.as_posix())
        marker = f'[Exact native JSON source]({relative} "cad-reference-native:{index}")'.encode("utf-8")
        parts.extend((body[cursor:start], marker))
        cursor = start + length
    parts.append(body[cursor:])
    front["pilotNativeBlocks"] = descriptors
    result = json.dumps(front, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8") + b"\n\n" + b"".join(parts)
    return result, True
