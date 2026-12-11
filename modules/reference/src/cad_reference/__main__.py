"""Command-line entrypoint. Run from the repository root."""
import argparse
from pathlib import Path

from cad_reference_comparison.registry import compare, load_registry, render_diff
from .render import build, write_json
from cad_reference_solidcraft.capture import capture_snapshot, verify_snapshot, capture_describe_snapshot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    b = sub.add_parser("build")
    b.add_argument("--source", type=Path, default=Path("reference"))
    b.add_argument("--out", type=Path, required=True)
    b.add_argument("--latest-only", action="store_true", help="Generate the latest reference and adjacent API changes only")
    d = sub.add_parser("diff")
    d.add_argument("before", type=Path)
    d.add_argument("after", type=Path)
    d.add_argument("--out", type=Path, required=True)
    for action in ("capture", "verify", "capture-describe"):
        p = sub.add_parser(action)
        p.add_argument("--image", required=True)
        p.add_argument("--version", required=True)
        if action == "capture":
            p.add_argument("--upstream-commit", required=True)
            p.add_argument("--runtime-release", required=True)
            p.add_argument("--out", type=Path, required=True)
        else:
            p.add_argument("--snapshot", type=Path, required=True)
            if action == "capture-describe":
                p.add_argument("--command", required=True)
    a = parser.parse_args()
    if a.action == "build":
        build(a.source, a.out, latest_only=a.latest_only)
    elif a.action == "diff":
        result = compare(load_registry(a.before), load_registry(a.after))
        a.out.mkdir(parents=True, exist_ok=True)
        write_json(a.out / "diff.json", result)
        (a.out / "diff.md").write_text(render_diff(result, a.before.parent.name, a.after.parent.name), encoding="utf-8")
    elif a.action == "capture":
        if a.out.exists() and any(a.out.iterdir()):
            parser.error("capture requires a new or empty version directory")
        capture_snapshot(image=a.image, version=a.version, upstream_commit=a.upstream_commit, runtime_release=a.runtime_release, out=a.out)
    elif a.action == "verify":
        verify_snapshot(image=a.image, version=a.version, snapshot=a.snapshot)
    else:
        if a.snapshot.exists():
            parser.error("refusing to overwrite describe evidence")
        capture_describe_snapshot(image=a.image, version=a.version, command=a.command, snapshot=a.snapshot)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
