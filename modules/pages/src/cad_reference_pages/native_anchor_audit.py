"""Audit native reference anchors using the actual independently rendered Hugo HTML."""
import argparse
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import unquote, urljoin, urlsplit


class NativePage(HTMLParser):
    """Observe content IDs and real links, excluding the theme's own permalinks."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.inside = False
        self.excerpt = False
        self.ids = set()
        self.links = []
        self.excerpt_links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "main" and attrs.get("id") == "content":
            self.inside = True
        if not self.inside:
            return
        anchor = attrs.get("id")
        if anchor:
            self.ids.add(anchor)
        if attrs.get("data-hextra-search-id") == "native-reference-text" or anchor == "native-reference-text":
            self.excerpt = True
        if tag == "a" and "href" in attrs and "subheading-anchor" not in attrs.get("class", "").split():
            self.links.append(attrs["href"])
            if self.excerpt:
                self.excerpt_links.append(attrs["href"])

    def handle_endtag(self, tag):
        if tag == "main":
            self.inside = False


def read_page(path):
    parser = NativePage()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    return parser


def local_fragments(links):
    return [unquote(link[1:]) for link in links if link.startswith("#") and len(link) > 1]


def audit(site, base_url):
    """Separate inherited unresolved native references from projection errors."""
    records = {}
    for lane in ("", "dev/"):
        for version in sorted((site / lane / "mitcad").iterdir()):
            if not version.is_dir() or not re.fullmatch(r"\d+\.\d+\.\d+", version.name):
                continue
            full = version / "native-reference.html"
            if not full.is_file():
                raise ValueError(f"Missing full native reference page: {full}")
            original = read_page(full)
            if not original.ids:
                raise ValueError(f"Full reference has no rendered anchors: {full}")
            full_url = urljoin(base_url.rstrip("/") + "/", full.relative_to(site).as_posix())
            full_path = urlsplit(full_url)
            native_links = Counter(local_fragments(original.links))
            excerpt_links = Counter()
            examples = {}
            excerpts = 0
            for category in ("commands", "queries", "features"):
                for path in sorted((version / category).glob("*.html")):
                    page = read_page(path)
                    if not page.excerpt:
                        continue
                    excerpts += 1
                    local = local_fragments(page.excerpt_links)
                    if local:
                        raise ValueError(f"Native excerpt contains unre-based fragment links: {path}: {local[:8]}")
                    url = urljoin(base_url.rstrip("/") + "/", path.relative_to(site).as_posix())
                    for href in page.excerpt_links:
                        if "native-reference.html" not in href:
                            continue
                        target = urlsplit(urljoin(url, href))
                        if (target.scheme, target.netloc, target.path) != (full_path.scheme, full_path.netloc, full_path.path):
                            raise ValueError(f"Native reference link escapes version/lane: {path}: {href}")
                        if target.fragment:
                            fragment = unquote(target.fragment)
                            excerpt_links[fragment] += 1
                            examples.setdefault(fragment, path.relative_to(site).as_posix())
            unresolved = sorted(set(excerpt_links) - original.ids)
            records[lane + version.name] = {
                "rendered_anchor_count": len(original.ids),
                "excerpt_pages": excerpts,
                "excerpt_fragment_links": sum(excerpt_links.values()),
                "resolved_excerpt_fragment_links": sum(count for key, count in excerpt_links.items() if key in original.ids),
                "unresolved_excerpt_fragments": [
                    {"fragment": key, "references": excerpt_links[key],
                     "also_present_in_full_native_links": key in native_links, "example": examples[key]}
                    for key in unresolved],
                "unresolved_full_reference_fragments": sorted(set(native_links) - original.ids),
                "resolved_excerpt_fragments": sorted(set(excerpt_links) & original.ids),
                "resolved_full_reference_fragments": sorted(set(native_links) & original.ids),
            }
    if not records:
        raise ValueError("No versioned Mitcad native reference pages were audited")
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    result = audit(args.site, args.base_url)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("Native anchor audit:", json.dumps({
        lane: {key: len(value) if isinstance(value, list) else value
               for key, value in counts.items()}
        for lane, counts in result.items()}, sort_keys=True))


if __name__ == "__main__":
    main()
