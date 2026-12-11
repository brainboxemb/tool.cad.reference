"""Build disposable developer and agent views from immutable source evidence."""
from __future__ import annotations

import json
from pathlib import Path
import re
import shutil

from cad_reference_comparison.registry import compare, load_registry, render_diff
from cad_reference_comparison.schema import load_complete, compare_schemas, render_schema_diff
from .mitcad_reference import build_backend as build_mitcad
from .content import generate_content
from cad_reference_solidcraft.capture import render_commands, normalized_registry


def write_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def build(source: Path, out: Path, *, latest_only=False) -> None:
    if out.exists() and any(out.iterdir()):
        raise ValueError(f"Output directory must be empty: {out}")
    if out.resolve() == source.resolve() or source.resolve() in out.resolve().parents:
        raise ValueError("Output must be outside source evidence")
    out.mkdir(parents=True, exist_ok=True)
    index = {}
    for backend in sorted(source.iterdir()):
        root = backend / "versions"
        if not root.is_dir():
            continue
        if backend.name == "mitcad":
            index[backend.name] = build_mitcad(backend, out / backend.name)
            continue
        versions = sorted((p for p in root.iterdir() if p.is_dir()), key=lambda p: tuple(int(x) for x in p.name.split(".")))
        previous = None
        previous_schemas = None
        index[backend.name] = []
        for version in versions:
            dest = out / backend.name / version.name
            dest.mkdir(parents=True)
            evidence = version / "canonical" if (version / "canonical" / "commands.json").is_file() else version
            registry = evidence / "commands.json"
            entry = {"version": version.name, "registry": registry.is_file()}
            index[backend.name].append(entry)
            if (evidence / "SOURCE.md").is_file():
                shutil.copyfile(evidence / "SOURCE.md", dest / "SOURCE.md")
            if evidence != version:
                shutil.copyfile(version / "SOURCE.md", dest / "HISTORICAL_SOURCE.md")
                entry["historical_source"] = True
            if not registry.is_file():
                (dest / "README.md").write_text("# Historical evidence only\n\nNo machine-readable registry; automatic diff unavailable.\n", encoding="utf-8")
                previous = None
                previous_schemas = None
                continue
            records = load_registry(registry)
            shutil.copyfile(registry, dest / "commands.json")
            descriptions = evidence / "describe"
            if descriptions.is_dir():
                shutil.copytree(descriptions, dest / "describe")
            manifest = evidence / "DESCRIBE_SOURCE.json"
            schemas = None
            if manifest.is_file():
                shutil.copyfile(manifest, dest / manifest.name)
                entry["describe"] = json.loads(manifest.read_text(encoding="utf-8"))
                schemas = load_complete(evidence, records)
            if backend.name == "solidcraft":
                (dest / "commands.md").write_text(render_commands(normalized_registry(list(records.values()))), encoding="utf-8")
            write_json(dest / "index.json", sorted(records))
            for key, record in sorted(records.items()):
                if not re.fullmatch(r"[A-Za-z0-9_.-]+", key) or key in {".", ".."}:
                    raise ValueError(f"Unsafe command ID: {key}")
                write_json(dest / "commands" / f"{key}.json", record)
            if previous:
                old_version, old_records = previous
                diff = compare(old_records, records)
                name = f"changes-from-{old_version}"
                write_json(dest / f"{name}.json", diff)
                (dest / f"{name}.md").write_text(render_diff(diff, old_version, version.name), encoding="utf-8")
                entry["compared_to"] = old_version
                entry["changes"] = {key: len(diff[key]) for key in ("added", "removed", "changed")}
            if schemas is not None and previous_schemas is not None:
                old_version, old_schemas = previous_schemas
                delta = compare_schemas(old_schemas, schemas)
                name = f"schema-changes-from-{old_version}"
                write_json(dest / f"{name}.json", delta)
                (dest / f"{name}.md").write_text(render_schema_diff(delta, old_version, version.name), encoding="utf-8")
                entry["schema_compared_to"] = old_version
                entry["schema_changes"] = {key: len(delta[key]) for key in ("added", "removed", "changed")}
            previous_schemas = (version.name, schemas) if schemas is not None else None
            previous = (version.name, records)
    # Compute comparisons from every immutable snapshot before choosing the
    # published view. Historical raw data is available from the source branch.
    write_json(out / "index.json", index)
    generate_content(out, source, latest_only=latest_only)
    if latest_only:
        for backend, versions in index.items():
            current = next(item for item in reversed(versions)
                           if item.get("registry") or item.get("native_reference"))
            for item in versions:
                if item != current:
                    shutil.rmtree(out / backend / item["version"])
            index[backend] = [current]
        write_json(out / "index.json", index)
        (out / "PAGES_SCOPE.txt").write_text("latest-reference-v1\n", encoding="utf-8")
    lines = ["# CAD backend reference", ""]
    for backend, versions in index.items():
        lines.extend([f"## {backend}", ""])
        for item in versions:
            v = item["version"]
            prefix = f"{backend}/{v}"
            if item.get("native_reference"):
                lines.append(f"- {v}: [native reference index]({prefix}/index.json), [source]({prefix}/SOURCE.json), [original reference]({prefix}/reference.md)")
            elif item["registry"]:
                lines.append(f"- {v}: [command index]({prefix}/index.json), [source]({prefix}/SOURCE.md)" + (f", [catalog]({prefix}/commands.md)" if backend == "solidcraft" else ""))
                if "compared_to" in item:
                    lines.append(f"  - [Changes from {item['compared_to']}]({prefix}/changes-from-{item['compared_to']}.md)")
            else:
                lines.append(f"- [{v}: historical evidence only]({prefix}/README.md)")
        lines.append("")
    lines.extend(["## Developer documentation", "", "[Generated Markdown reference](content/_index.md)", ""])
    (out / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
