"""Compare the selected Pages candidate with the current static baseline."""
import argparse
import json
from pathlib import Path

from .payload import measure_payload
from .native_store import BACKENDS


def compare(original, candidate, *, preserve_native=False):
    old = measure_payload(original)
    new = measure_payload(candidate)
    if new["over_limit"]:
        raise ValueError("Selected candidate exceeds the published site limit")
    if new["total_bytes"] >= old["total_bytes"]:
        raise ValueError("Selected candidate did not reduce site size")
    html_routes = sorted(path.relative_to(original) for path in original.rglob("*.html") if path.is_file())
    missing = [path for path in html_routes if not (candidate / path).is_file()]
    if missing:
        raise ValueError(f"Missing original HTML routes: {missing[:5]} ({len(missing)} total)")
    native_files = 0
    if preserve_native:
        for lane in (Path("."), Path("dev")):
            roots = [original / lane / backend for backend in BACKENDS]
            paths = [path for root in roots for path in root.rglob("*")
                     if path.is_file() and path.suffix.lower() != ".html"]
            paths.extend(original / lane / name for name in
                         ("index.json", "README.md", "REFERENCE_FORMAT.json", "SOURCE_COMMIT.txt"))
            for path in paths:
                if not path.is_file():
                    raise ValueError(f"Missing baseline evidence: {path}")
                relative = path.relative_to(original)
                target = candidate / relative
                if not target.is_file() or target.read_bytes() != path.read_bytes():
                    raise ValueError(f"Original native bytes changed: {relative}")
                native_files += 1
    return {"original": old, "candidate": new,
            "saved_bytes": old["total_bytes"] - new["total_bytes"],
            "file_count_delta": new["total_files"] - old["total_files"],
            "original_html_routes_verified": len(html_routes),
            "original_native_files_verified": native_files,
            "native_url_compatibility_required": preserve_native}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--original", required=True, type=Path)
    parser.add_argument("--candidate", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    parser.add_argument("--preserve-native", action="store_true")
    args = parser.parse_args()
    result = compare(args.original, args.candidate, preserve_native=args.preserve_native)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
