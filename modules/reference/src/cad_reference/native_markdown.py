"""Rebase fragment links from captured excerpts to their full native document."""
import re


FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
# Handle escaped punctuation and code spans before a link destination. Only
# plain, fragment-only inline destinations are projected; native text outside
# that syntax, including code examples, is retained.
INLINE = re.compile(
    r"\\[^\n]|(?<!\x60)(?P<ticks>\x60+)(?!\x60).*?(?<!\x60)(?P=ticks)(?!\x60)"
    r"|(?P<link>\]\((?P<fragment>#[A-Za-z0-9_%.:\-]+)(?=[ \t)]))",
    re.DOTALL,
)


def rebase_fragments(markdown, target):
    """Return a readable excerpt whose original fragment links have full scope."""
    parts, prose, opened = [], [], None

    def flush():
        if not prose:
            return

        def replace(match):
            if match.group("link") is None:
                return match.group()
            return "](" + target + match.group("fragment")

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
