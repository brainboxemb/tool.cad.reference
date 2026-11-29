"""Assemble stable and development reference views from one build checkout."""
import argparse
from html import escape
import json
from pathlib import Path
import shutil

from cad_reference.command_pages import detail, catalog
from cad_reference.history import build_history
from .theme import theme_scope
from cad_reference_comparison.schema import schema_diff_html
from cad_reference.mitcad_reference import render_version as render_mitcad
from cad_reference_publication.publish import git, remote_sha, fetch_parent, output_tree, publish_tree


def page(title, body):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><style>
body{{font:16px/1.6 system-ui,sans-serif;max-width:76rem;margin:2rem auto;padding:0 1.3rem;color:#203040}}
a{{color:#1261a0}} code{{overflow-wrap:anywhere}} table{{border-collapse:collapse;width:100%}}
td,th{{text-align:left;vertical-align:top;padding:.45rem;border-bottom:1px solid #d5dce2}}
pre{{background:#f1f5f8;padding:1rem;overflow:auto;white-space:pre-wrap;overflow-wrap:anywhere}} input{{width:min(100%,36rem);padding:.6rem;font:inherit}} details{{margin:.7rem 0}} nav{{padding-bottom:1rem;border-bottom:1px solid #d5dce2}} small{{color:#526371}}
</style></head><body>{body}</body></html>"""


def render_scope(source, target, lane):
    target.mkdir(parents=True, exist_ok=True)
    index = json.loads((source / "index.json").read_text(encoding="utf-8"))
    sha = (source / "SOURCE_COMMIT.txt").read_text(encoding="utf-8").strip()
    if len(sha) != 40 or any(c not in "0123456789abcdef" for c in sha):
        raise ValueError(f"Invalid source commit in {source}")
    shutil.copytree(source, target, dirs_exist_ok=True)
    switch = '<a href="dev/">Development preview</a>' if lane == "main" else '<a href="../">Stable reference</a>'
    parts = [f"<nav>{switch} · <a href='index.json'>Machine index</a></nav>", f"<h1>CAD reference — {lane}</h1>", f"<p><small>Source commit: <code>{sha}</code></small></p>"]
    for backend, versions in index.items():
        history = build_history(target / backend, versions) if backend == "solidcraft" else {}
        backend_parts = [f'<nav><a href="../">Reference index</a></nav><h1>{escape(backend.title())}</h1><p>Select an exact captured release.</p><ul>']
        parts.append(f'<h2><a href="{escape(backend)}/">{escape(backend.title())}</a></h2><ul>')
        for item in versions:
            version = item["version"]
            prefix = f"{backend}/{version}"
            if item.get("native_reference"):
                parts.append(f'<li><a href="{escape(prefix)}/">{escape(version)}</a> — headless MCP reference</li>')
                backend_parts.append(f'<li><a href="{escape(version)}/">{escape(version)}</a> — headless MCP reference</li>')
                render_mitcad(target / prefix, item, page)
                continue
            if not item["registry"]:
                parts.append(f"<li>{escape(version)} — historical evidence only</li>")
                continue
            base = target / prefix
            ids = json.loads((base / "index.json").read_text(encoding="utf-8"))
            parts.append(f'<li><a href="{escape(prefix)}/">{escape(version)}</a> — {len(ids)} commands</li>')
            backend_parts.append(f'<li><a href="{escape(version)}/">{escape(version)}</a> — {len(ids)} commands</li>')
            records = []
            for key in ids:
                record = json.loads((base / "commands" / f"{key}.json").read_text(encoding="utf-8"))
                records.append(record)
                detail(base, backend, version, record, versions, target, page, history.get(key, []))
            registry = catalog(records)
            sources = ['<a href="index.json">Command index (JSON)</a>', '<a href="SOURCE.md">Source evidence</a>']
            if (base / "commands.json").is_file():
                sources.append('<a href="commands.json">Full registry (JSON)</a>')
            coverage_text = ""
            if "describe" in item:
                coverage = item["describe"]
                coverage_text = f'<p>{coverage["input_schema_count"]} input and {coverage["output_schema_count"]} output schemas.</p>'
                sources.append('<a href="DESCRIBE_SOURCE.json">Capture provenance</a>')
            evidence = '<details class="api-disclosure"><summary>Source data and capture coverage</summary>' + coverage_text + "<p>" + " · ".join(sources) + "</p><p>Registry metadata does not prove runtime behavior.</p></details>"
            changes = ""
            if "compared_to" in item:
                old = item["compared_to"]
                diff = json.loads((base / f"changes-from-{old}.json").read_text(encoding="utf-8"))
                changes = f'<h2>Changes from {escape(old)}</h2><p><a href="changes-from-{escape(old)}.json">Exact JSON diff</a> · <a href="changes-from-{escape(old)}.md">Markdown diff</a></p>'
                for category in ("added", "removed", "changed"):
                    entries = diff[category]
                    changes += f"<details><summary>{category.title()} ({len(entries)})</summary><ul>"
                    changes += "".join(f"<li><code>{escape(key)}</code></li>" for key in entries)
                    changes += "</ul></details>"
            if "schema_compared_to" in item:
                old = item["schema_compared_to"]
                delta = json.loads((base / f"schema-changes-from-{old}.json").read_text(encoding="utf-8"))
                changes += schema_diff_html(delta, old)
            if changes:
                (base / "changes.html").write_text(page(f"{backend} {version} changes", '<nav><a href="./">Version catalog</a></nav><h1>Version changes</h1>' + changes), encoding="utf-8")
                changes = '<p><a class="api-button" href="changes.html">Compare with previous release →</a></p>'
            release_links = '<div class="section-links" aria-label="Captured releases">'
            for other in reversed(versions):
                if other.get("registry"):
                    v = escape(other["version"])
                    current = ' aria-current="page"' if other["version"] == version else ""
                    release_links += f'<a href="../{v}/"{current}>{v}</a>'
            release_links += "</div>"
            content = f'<nav class="api-eyebrow"><a href="../../">Reference</a> / <a href="../">{escape(backend.title())}</a></nav><h1>{escape(backend.title())} {escape(version)}</h1><p>{len(ids)} registered commands.</p>{release_links}{changes}{evidence}{registry}'
            (base / "index.html").write_text(page(f"{backend} {version}", content), encoding="utf-8")
        parts.append("</ul>")
        backend_parts.append("</ul>")
        (target / backend / "index.html").write_text(page(backend.title(), "".join(backend_parts)), encoding="utf-8")
    (target / "index.html").write_text(page("CAD reference", "".join(parts)), encoding="utf-8")


def assemble(build, out, *, theme=None, base_url=None):
    if out.exists() and any(out.iterdir()):
        raise ValueError("Pages output must be empty")
    for lane in ("main", "dev"):
        if not (build / lane / "index.json").is_file():
            raise ValueError(f"Missing build scope {lane}")
    render_scope(build / "main", out, "main")
    if theme is not None:
        theme_scope(out, theme, base_url)
    render_scope(build / "dev", out / "dev", "dev")
    if theme is not None:
        theme_scope(out / "dev", theme, base_url.rstrip("/") + "/dev/")
    (out / ".nojekyll").write_text("", encoding="utf-8")


def publish_pages(repo, build, out, *, theme=None, base_url=None):
    source = git(build, "rev-parse", "HEAD")
    if remote_sha(repo, "build") != source:
        raise RuntimeError("Build advanced; refusing stale Pages publication")
    assemble(build, out, theme=theme, base_url=base_url)
    (out / "BUILD_COMMIT.txt").write_text(source + "\n", encoding="utf-8")
    tree = output_tree(repo, out)
    parent = fetch_parent(repo, "gh-pages")
    if remote_sha(repo, "build") != source:
        raise RuntimeError("Build advanced during Pages assembly")
    return publish_tree(repo, "gh-pages", tree, parent, f"Pages from build {source}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--publish", action="store_true")
    parser.add_argument("--theme", type=Path)
    parser.add_argument("--base-url")
    args = parser.parse_args()
    if bool(args.theme) != bool(args.base_url):
        parser.error("--theme and --base-url are required together")
    options = {"theme": args.theme.resolve() if args.theme else None, "base_url": args.base_url}
    if args.publish:
        print(publish_pages(Path.cwd(), args.build.resolve(), args.out.resolve(), **options))
    else:
        assemble(args.build, args.out, **options)
