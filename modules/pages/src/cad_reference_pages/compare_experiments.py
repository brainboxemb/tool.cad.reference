"""Compare full publication candidates without modifying or publishing any site."""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path

from .payload import measure_payload


class CodeBlocks(HTMLParser):
    """Read semantic code text independent of syntax-highlighting markup."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pre = False
        self.code = None
        self.blocks = []
        self.spans = 0

    def handle_starttag(self, tag, attrs):
        if tag == "pre":
            self.pre = True
        elif tag == "code" and self.pre:
            self.code = []
        elif tag == "span" and self.pre:
            self.spans += 1

    def handle_endtag(self, tag):
        if tag == "code" and self.code is not None:
            self.blocks.append("".join(self.code).rstrip("\n"))
            self.code = None
        elif tag == "pre":
            self.pre = False

    def handle_data(self, data):
        if self.code is not None:
            self.code.append(data)


def code_blocks(path):
    parser = CodeBlocks()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    return parser


def compare(original, compact, pilot):
    """Require matching code text in representative real pages and smaller payloads."""
    result = {name: measure_payload(path) for name, path in (
        ("original", original), ("compact", compact), ("pilot", pilot))}
    samples = []
    for lane in ("", "dev"):
        for route in ("solidcraft/0.61.0/commands/solid.box.html",
                      "mitcad/0.86.0/commands/add_feature.html"):
            relative = Path(lane) / route
            full = code_blocks(original / relative)
            plain = code_blocks(compact / relative)
            if not full.blocks or plain.blocks != full.blocks or plain.spans:
                raise ValueError(f"Compact code text or markup mismatch: {relative}")
            samples.append({"route": relative.as_posix(),
                            "original_bytes": (original / relative).stat().st_size,
                            "compact_bytes": (compact / relative).stat().st_size,
                            "pilot_bytes": (pilot / relative).stat().st_size,
                            "code_blocks": len(full.blocks),
                            "removed_code_spans": full.spans})
    result["samples"] = samples
    for name in ("compact", "pilot"):
        if result[name]["total_bytes"] >= result["original"]["total_bytes"]:
            raise ValueError(f"Experiment did not reduce total payload: {name}")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--original", required=True, type=Path)
    parser.add_argument("--compact", required=True, type=Path)
    parser.add_argument("--pilot", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    result = compare(args.original, args.compact, args.pilot)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
