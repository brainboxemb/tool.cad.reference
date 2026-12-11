"""Plain Markdown primitives. No website presentation or HTML generation."""
import hashlib
import json
import re


def text(value):
    """Treat native prose as text, not executable markup or Markdown links."""
    value = " ".join(str(value).split())
    return re.sub(r'([\\`*_{}\[\]<>|])', r'\\\1', value)


def code(value):
    value = str(value).replace("\n", " ")
    delimiter = "`" * (max((len(m) for m in re.findall(r"`+", value)), default=0) + 1)
    return delimiter + " " + value.replace("|", r"\|") + " " + delimiter


def fence(value, language="json"):
    content = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2)
    delimiter = "`" * max(3, max((len(m) for m in re.findall(r"`+", content)), default=0) + 1)
    return f"{delimiter}{language}\n{content}\n{delimiter}"


class NativeFence(str):
    """Ordinary Markdown fence with a reference to its existing JSON source."""

    def __new__(cls, value, source, pointer=()):
        rendered = fence(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2))
        instance = super().__new__(cls, rendered)
        instance.source = source.as_posix()
        instance.pointer = list(pointer)
        return instance


def native_fence(value, source, pointer=()):
    return NativeFence(value, source, pointer)


def table(headers, rows):
    return ["| " + " | ".join(headers) + " |",
            "| " + " | ".join("---" for _ in headers) + " |",
            *("| " + " | ".join(row) + " |" for row in rows), ""]


def link(label, path):
    return f"[{text(label)}]({path})"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_page(root, relative, title, body, **metadata):
    """JSON front matter is metadata only; the remainder is ordinary Markdown."""
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    route = ("/" + relative.parent.as_posix().strip(".") + "/").replace("//", "/") if relative.name == "_index.md" else "/" + relative.with_suffix(".html").as_posix()
    front = {"title": title, "type": "reference", "url": route, **metadata}
    body = list(body)
    blocks = []
    offset = 0
    for part in body:
        encoded = part.encode("utf-8")
        if isinstance(part, NativeFence):
            blocks.append({"source": part.source, "pointer": part.pointer,
                           "offset": offset, "length": len(encoded),
                           "sha256": hashlib.sha256(encoded).hexdigest()})
        offset += len(encoded) + 1
    if blocks:
        front["nativeBlocks"] = blocks
    path.write_text(json.dumps(front, ensure_ascii=False, sort_keys=True, indent=2) + "\n\n" + "\n".join(body).rstrip() + "\n", encoding="utf-8")
