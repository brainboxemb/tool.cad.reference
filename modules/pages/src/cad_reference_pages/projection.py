"""Shared publication projection primitives, independent of renderer selection."""
import hashlib
from pathlib import Path
import shutil

from .theme import read_format


def source_sha(scope):
    sha = (scope / "SOURCE_COMMIT.txt").read_text(encoding="utf-8").strip()
    if len(sha) != 40 or any(c not in "0123456789abcdef" for c in sha):
        raise ValueError(f"Invalid source commit in {scope}")
    return sha


def conventional_url(relative):
    """The generator's public URL convention; validate it before using it in JS."""
    if not relative.parts or relative.parts[0] != "content" or relative.suffix != ".md":
        raise ValueError(f"Invalid document path: {relative}")
    document = Path(*relative.parts[1:])
    if document.name == "_index.md":
        directory = document.parent.as_posix()
        return "/" if directory == "." else "/" + directory + "/"
    return "/" + document.with_suffix(".html").as_posix()


def prepare_static(source, stage, *, skip=()):
    """Copy existing native evidence unchanged; content and Hugo data are separate."""
    read_format(source)
    source_sha(source)
    static = stage / "static"
    static.mkdir(parents=True)
    for path in source.iterdir():
        if path.name in {"content", "data"} or path.name in skip:
            continue
        if path.name in {"_pilot", "_documents", "_viewer", "_packs", "_native", "_native-manifests", "_native-index.json", "dev"}:
            raise ValueError(f"Reserved pilot path: {path.name}")
        target = static / path.name
        if path.is_dir():
            shutil.copytree(path, target)
        else:
            shutil.copyfile(path, target)
    (static / "_pilot").mkdir()
    return static


def store_bytes(raw, objects):
    digest = hashlib.sha256(raw).hexdigest()
    objects.mkdir(parents=True, exist_ok=True)
    obj = objects / (digest + ".md")
    if not obj.exists():
        obj.write_bytes(raw)
    elif obj.read_bytes() != raw:
        raise ValueError(f"Content address collision: {digest}")
    return obj


def store_document(path, objects):
    return store_bytes(path.read_bytes(), objects)


