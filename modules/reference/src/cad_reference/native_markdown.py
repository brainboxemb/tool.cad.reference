"""Rebase fragment links from captured excerpts to their full native document."""
import posixpath
import re


FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
# Handle escaped punctuation and code spans before a link destination. Only
# plain, fragment-only inline destinations are projected; native text outside
# that syntax, including code examples, is retained.
INLINE = re.compile(
    r"\\[^\n]|(?<!\x60)(?P<ticks>\x60+)(?!\x60).*?(?<!\x60)(?P=ticks)(?!\x60)"
    r"|(?P<link>\]\((?P<destination>#[A-Za-z0-9_%.:\-]+|\.\./[A-Za-z0-9_./-]+(?:#[A-Za-z0-9_%.:\-]+)?)(?=[ \t)]))",
    re.DOTALL,
)


def rebase_fragments(markdown, target, upstream_commit=None):
    """Project native links in the context of their original full document."""
    if upstream_commit is not None and not re.fullmatch(r"[a-f0-9]{40}", upstream_commit):
        raise ValueError("Invalid native upstream revision")
    parts, prose, opened = [], [], None

    def flush():
        if not prose:
            return

        def replace(match):
            if match.group("link") is None:
                return match.group()
            destination = match.group("destination")
            if destination.startswith("#"):
                return "](" + target + destination
            if upstream_commit:
                path, separator, fragment = destination.partition("#")
                resolved = posixpath.normpath(posixpath.join("core/model-api/src", path))
                if resolved != "." and not resolved.startswith(("../", "/")):
                    return ("](https://github.com/mitcad/Mitcad/blob/" + upstream_commit + "/"
                            + resolved + separator + fragment)
            return match.group()

        parts.append(INLINE.sub(replace, "".join(prose)))
        prose.clear()

    for line in markdown.splitlines(keepends=True):
        marker = FENCE.match(line.rstrip("\r\n"))
        if opened:
            parts.append(line)
            if marker and marker[1][0] == opened[0] and len(marker[1]) >= len(opened) and not marker[2].strip():
                opened = None
        elif marker and (marker[1][0] == "~" or "\x60" not in marker[2]):
            flush()
            opened = marker[1]
            parts.append(line)
        else:
            prose.append(line)
    flush()
    return "".join(parts)
