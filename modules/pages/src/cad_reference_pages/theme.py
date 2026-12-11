"""Stage prepared Markdown, data and static evidence for Hugo. No API interpretation."""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

FORMAT = {"content": "markdown", "version": 1}


def read_format(root):
    path = root / "REFERENCE_FORMAT.json"
    if not path.is_file() or json.loads(path.read_text(encoding="utf-8")) != FORMAT:
        raise ValueError(f"Incompatible reference format: {root}")


def routes(content):
    result = {}
    for path in sorted(content.rglob("*.md")):
        front, _ = json.JSONDecoder().raw_decode(path.read_text(encoding="utf-8"))
        if "referenceBody" in front or not front.get("url", "").startswith("/"):
            raise ValueError(f"Invalid Markdown page: {path}")
        route = front["url"].lstrip("/")
        route = route + "index.html" if not route or route.endswith("/") else route
        if ".." in Path(route).parts or route in result:
            raise ValueError(f"Unsafe or duplicate page route: {route}")
        result[route] = path
    if "index.html" not in result:
        raise ValueError("Missing Markdown home page")
    return result


def theme_scope(source, target, template, base_url, *, compact=False):
    read_format(source)
    read_format(template)
    expected = routes(source / "content")
    if target.exists() and any(target.iterdir()):
        raise ValueError(f"Non-empty site destination: {target}")
    with tempfile.TemporaryDirectory(prefix="reference-hextra-") as directory:
        root = Path(directory)
        site, output = root / "site", root / "public"
        shutil.copytree(template, site)
        shutil.copytree(source / "content", site / "content", dirs_exist_ok=True)
        shutil.copytree(source / "data", site / "data", dirs_exist_ok=True)
        static = site / "static"
        static.mkdir(exist_ok=True)
        for path in source.iterdir():
            if path.name in {"content", "data"}:
                continue
            if path.is_dir():
                shutil.copytree(path, static / path.name, dirs_exist_ok=True)
            else:
                shutil.copyfile(path, static / path.name)
        command = ["hugo", "--source", str(site), "--destination", str(output), "--baseURL", base_url]
        if compact:
            # Experiment only: retain Hextra and ordinary HTML, omit token-level code spans.
            hook = site / "layouts/_markup/render-codeblock.html"
            if hook.exists():
                raise ValueError(f"Refusing to overwrite an existing code-block hook: {hook}")
            hook.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(site / "experiments/compact-codeblock.html", hook)
            command.append("--minify")
        subprocess.run(command, check=True)
        for route in expected:
            page = output / route
            if not page.is_file() or 'class="reference-body ' not in page.read_text(encoding="utf-8"):
                raise RuntimeError(f"Hextra route missing or not themed: {route}")
        for path in static.rglob("*"):
            if path.is_file():
                dest = output / path.relative_to(static)
                if not dest.is_file() or path.read_bytes() != dest.read_bytes():
                    raise RuntimeError(f"Static evidence changed: {path.relative_to(static)}")
        shutil.copytree(output, target, dirs_exist_ok=True)
