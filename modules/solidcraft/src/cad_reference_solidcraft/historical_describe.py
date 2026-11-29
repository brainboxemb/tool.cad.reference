"""Reproduce the full describe evidence for historical qualified SolidCraft versions."""
from pathlib import Path
from cad_reference_solidcraft.describe import capture

PINS = (
    ("0.42.0", "v0.3.2", "0.42.0/canonical"),
    ("0.43.0", "v0.3.3", "0.43.0"),
    ("0.45.0", "v0.3.4", "0.45.0"),
    ("0.48.1", "v0.3.5", "0.48.1"),
    ("0.49.0", "v0.3.6", "0.49.0"),
)

def main():
    for version, release, directory in PINS:
        capture(Path("reference/solidcraft/versions") / directory,
                f"ghcr.io/brainboxemb/cad-solidcraft:{release}", version, 80)

if __name__ == "__main__":
    main()
