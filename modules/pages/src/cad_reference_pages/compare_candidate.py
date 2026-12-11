"""Compare the selected Pages candidate with the current static baseline."""
import argparse
import json
from pathlib import Path

from .payload import measure_payload


def compare(original, candidate):
    old = measure_payload(original)
    new = measure_payload(candidate)
    if new["over_limit"]:
        raise ValueError("Selected candidate exceeds the published site limit")
    if new["total_bytes"] >= old["total_bytes"]:
        raise ValueError("Selected candidate did not reduce site size")
    return {"original": old, "candidate": new,
            "saved_bytes": old["total_bytes"] - new["total_bytes"],
            "file_count_delta": new["total_files"] - old["total_files"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--original", required=True, type=Path)
    parser.add_argument("--candidate", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    args = parser.parse_args()
    result = compare(args.original, args.candidate)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
