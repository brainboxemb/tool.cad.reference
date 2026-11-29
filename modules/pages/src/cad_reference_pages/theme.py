"""Wrap generated reference pages in Hextra without changing any public data routes."""
from html import unescape
import json
from pathlib import Path
import shutil
import subprocess
import tempfile


def content_entry(relative, html):
    title = html.partition("<title>")[2].partition("</title>")[0]
    body = html.partition("<body>")[2].rpartition("</body>")[0]
    if not title or not body:
        raise ValueError(f"Unexpected generated HTML: {relative}")
    if relative.name == "index.html":
        path = relative.parent / "_index.md"
        route = "/" if relative.parent == Path(".") else f"/{relative.parent.as_posix()}/"
    else:
        path = relative.with_suffix(".md")
        route = "/" + relative.as_posix()
    data = {"title": unescape(title), "type": "reference", "url": route, "referenceBody": body}
    parts = relative.parts
    if len(parts) >= 3 and parts[0] in {"solidcraft", "mitcad"}:
        data["referenceBackend"], data["referenceVersion"] = parts[:2]
        if len(parts) == 4:
            data["referenceCategory"] = parts[2]
            if parts[0] == "solidcraft" and parts[2] == "commands":
                data["referenceCategory"] = relative.stem.split(".", 1)[0]
    return path, data


def navigation_data(target):
    """Project only native names and counts; Hugo owns navigation presentation."""
    index = json.loads((target / "index.json").read_text(encoding="utf-8"))
    result = {}
    for backend, versions in index.items():
        releases = []
        categories = {}
        for item in reversed(versions):
            version = item["version"]
            if not (item.get("registry") or item.get("native_reference")):
                continue
            releases.append(version)
            ids = json.loads((target / backend / version / "index.json").read_text(encoding="utf-8"))
            counts = {}
            if item.get("registry"):
                for key in ids:
                    group = key.split(".", 1)[0]
                    counts[group] = counts.get(group, 0) + 1
            else:
                counts = {key: len(names) for key, names in ids.items()}
            categories[version] = [{"name": name, "count": count} for name, count in sorted(counts.items())]
        result[backend] = {"versions": releases, "categories": categories}
    return result


def theme_scope(target, template, base_url):
    target = target.resolve()
    with tempfile.TemporaryDirectory(prefix="reference-hextra-") as directory:
        root = Path(directory)
        site, output = root / "site", root / "public"
        shutil.copytree(template, site)
        static, content = site / "static", site / "content"
        data_dir = site / "data"
        data_dir.mkdir(exist_ok=True)
        (data_dir / "reference_navigation.json").write_text(json.dumps(navigation_data(target), ensure_ascii=False, sort_keys=True), encoding="utf-8")
        static.mkdir(exist_ok=True)
        content.mkdir(exist_ok=True)
        routes = []
        for path in sorted(target.rglob("*")):
            if not path.is_file():
                continue
            relative = path.relative_to(target)
            if path.suffix == ".html":
                routes.append(relative)
                doc, data = content_entry(relative, path.read_text(encoding="utf-8"))
                dest = content / doc
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(json.dumps(data, ensure_ascii=False) + "\n", encoding="utf-8")
            else:
                dest = static / relative
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, dest)
        subprocess.run(["hugo", "--source", str(site), "--destination", str(output), "--baseURL", base_url], check=True)
        for route in routes:
            page = output / route
            if not page.is_file() or 'class="reference-body ' not in page.read_text(encoding="utf-8"):
                raise RuntimeError(f"Hextra route missing or not themed: {route}")
        for path in static.rglob("*"):
            if path.is_file() and (not (output / path.relative_to(static)).is_file() or path.read_bytes() != (output / path.relative_to(static)).read_bytes()):
                raise RuntimeError(f"Generated data route changed: {path.relative_to(static)}")
        shutil.rmtree(target)
        shutil.copytree(output, target)
