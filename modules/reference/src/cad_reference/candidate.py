"""Stage a complete, independently re-read capture for review, never acceptance."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import tempfile

from cad_reference_solidcraft.capture import capture_snapshot, verify_snapshot
from cad_reference_solidcraft.describe import capture as capture_describe
from cad_reference_comparison.registry import load_registry
from cad_reference_comparison.schema import load_complete
from cad_reference_mitcad.capture import capture as capture_mitcad
from cad_reference_mitcad.snapshot import validate_snapshot

REPOSITORIES = {
    "solidcraft": "ghcr.io/brainboxemb/cad-solidcraft",
    "mitcad": "ghcr.io/brainboxemb/cad-mitcad",
}
VERSION = r"[0-9]+\.[0-9]+\.[0-9]+"


def pinned_image(backend, release):
    repo = REPOSITORIES[backend]
    tag = f"{repo}:{release}"
    subprocess.run(["docker", "pull", tag], check=True)
    digests = json.loads(subprocess.check_output(
        ["docker", "image", "inspect", "--format", "{{json .RepoDigests}}", tag], text=True))
    matches = {value for value in (digests or [])
               if re.fullmatch(re.escape(repo) + r"@sha256:[0-9a-f]{64}", value)}
    if len(matches) != 1:
        raise RuntimeError(f"Cannot resolve a unique repository digest for {tag}")
    return tag, matches.pop()


def capture(backend, version, runtime_release, upstream_commit, out):
    if backend not in REPOSITORIES or not re.fullmatch(VERSION, version):
        raise ValueError("Select a supported backend and exact numeric release version")
    if not re.fullmatch("v" + VERSION, runtime_release):
        raise ValueError("Expected an exact released runtime tag, e.g. v0.3.8")
    if not re.fullmatch(r"[0-9a-f]{40}", upstream_commit):
        raise ValueError("Expected a complete upstream commit SHA")
    out = Path(out).resolve()
    evidence = (Path.cwd() / "reference").resolve()
    if out == evidence or evidence in out.parents:
        raise ValueError("Candidate output must be outside accepted evidence")
    if out.exists():
        raise FileExistsError(out)
    tag, image = pinned_image(backend, runtime_release)
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".candidate-", dir=out.parent) as temp:
        stage = Path(temp) / "candidate"
        target = stage / backend / "versions" / version
        if backend == "solidcraft":
            capture_snapshot(image=image, version=version, upstream_commit=upstream_commit,
                             runtime_release=runtime_release, out=target)
            verify_snapshot(image=image, version=version, snapshot=target / "commands.json")
            capture_describe(target, image, version)
            rows = load_registry(target / "commands.json")
            load_complete(target, rows)
        else:
            capture_mitcad(image, version, upstream_commit, target)
            validate_snapshot(target)
        manifest = {
            "backend": backend, "version": version,
            "runtime_release": runtime_release, "runtime_tag": tag, "runtime_image": image,
            "upstream_commit": upstream_commit,
            "upstream_pin_status": "provided by operator; review against release sources",
            "status": "candidate; not accepted evidence",
            "snapshot": target.relative_to(stage).as_posix(),
        }
        (stage / "CANDIDATE.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        if out.exists():
            raise FileExistsError(out)
        stage.rename(out)
    return manifest


def verify_recapture(candidate_dir, accepted_dir, backend):
    """Compare native JSON and capture metadata without replacing accepted evidence."""
    candidate_dir, accepted_dir = Path(candidate_dir), Path(accepted_dir)
    manifest_name = "DESCRIBE_SOURCE.json" if backend == "solidcraft" else "SOURCE.json"
    def records(directory):
        return {p.relative_to(directory): p for p in directory.rglob("*.json")
                if p.relative_to(directory).as_posix() != manifest_name}
    before, after = records(accepted_dir), records(candidate_dir)
    if not before or before.keys() != after.keys():
        raise ValueError("Recapture JSON coverage differs from accepted evidence")
    for path in sorted(before):
        if before[path].read_bytes() != after[path].read_bytes():
            raise ValueError(f"Native recapture differs: {path}")
    old = json.loads((accepted_dir / manifest_name).read_text(encoding="utf-8"))
    new = json.loads((candidate_dir / manifest_name).read_text(encoding="utf-8"))
    # Accepted snapshots used a tag; the candidate uses a resolved digest.
    old.pop("runtime_image")
    new.pop("runtime_image")
    if old != new:
        raise ValueError("Recapture metadata differs from accepted evidence")
    return len(before)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backend", choices=sorted(REPOSITORIES), required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--runtime-release", required=True)
    parser.add_argument("--upstream-commit", required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--verify-against", type=Path,
                        help="Compare a recapture with an existing accepted version directory")
    args = parser.parse_args()
    manifest = capture(args.backend, args.version, args.runtime_release, args.upstream_commit, args.out)
    if args.verify_against is not None:
        count = verify_recapture(args.out / manifest["snapshot"], args.verify_against, args.backend)
        print(f"Verified {count} native JSON files against accepted evidence")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
