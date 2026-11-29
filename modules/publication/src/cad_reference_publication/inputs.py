"""Classify repository maintenance documents separately from build inputs.

Fail closed: every path is a build input except the explicitly excluded docs.
Native reference Markdown and the Hugo site remain build inputs.
"""
import argparse
from pathlib import Path
import subprocess


def maintenance_path(path: bytes) -> bool:
    return path in {b"README.md", b"AGENTS.md"} or path.startswith(b"docs/")


def inputs_changed(repo, before, after):
    paths = subprocess.check_output(
        ["git", "-C", str(repo), "diff", "--name-only", "--no-renames", "-z", before, after, "--"]
    ).split(b"\0")
    return any(not maintenance_path(path) for path in paths if path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", required=True)
    parser.add_argument("--after", default="HEAD")
    args = parser.parse_args()
    print("changed=" + str(inputs_changed(Path.cwd(), args.before, args.after)).lower())


if __name__ == "__main__":
    main()
