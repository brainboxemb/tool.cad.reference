"""Plain Markdown primitives. No website presentation or HTML generation."""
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
    path.write_text(json.dumps(front, ensure_ascii=False, sort_keys=True, indent=2) + "\n\n" + "\n".join(body).rstrip() + "\n", encoding="utf-8")
