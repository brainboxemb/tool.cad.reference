"""Reproduce the two missing historical snapshots using explicit runtime pins."""
from pathlib import Path
import tempfile
import shutil

from cad_reference_solidcraft.capture import capture_snapshot, verify_snapshot

PINS = (
    ("0.42.0", "v0.3.2", "1b1e940cc48e4d1d5d01971a4be20e2e55647066", "0.42.0/canonical"),
    ("0.43.0", "v0.3.3", "8ba46e9e2181396a9b5903b98031399aef61cf26", "0.43.0"),
)


def main():
    root = Path("reference/solidcraft/versions")
    with tempfile.TemporaryDirectory() as temp:
        staged = []
        for version, release, commit, relative in PINS:
            dest = root / relative
            image = f"ghcr.io/brainboxemb/cad-solidcraft:{release}"
            if dest.exists():
                verify_snapshot(image=image, version=version, snapshot=dest / "commands.json")
                continue
            stage = Path(temp) / version
            count = capture_snapshot(image=image, version=version, upstream_commit=commit, runtime_release=release, out=stage)
            verify_snapshot(image=image, version=version, snapshot=stage / "commands.json")
            print(f"Verified {version}: {count} commands", flush=True)
            staged.append((stage, dest))
        for stage, dest in staged:
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(stage, dest)


if __name__ == "__main__":
    main()
