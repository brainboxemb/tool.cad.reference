"""Conservative reading aid for native registry prose, not a parameter grammar."""
from .markdown import table, text


def schema_status(captured, field):
    """Distinguish lack of capture, missing field and explicit native null."""
    if captured is None:
        return "Not captured"
    if field not in captured:
        return "Field absent"
    return "Native null" if captured[field] is None else "Available"


def parameter_clauses(value):
    """Split only at top-level semicolons, retaining every character.

    Alternatives, comma groups and nested constraints stay together. If the
    notation is unbalanced, keep the entire original summary as one clause.
    """
    stack = []
    closing = {"(": ")", "[": "]", "{": "}"}
    quote = None
    escaped = False
    start = 0
    clauses = []
    for index, char in enumerate(value):
        if quote is not None:
            if escaped:
                escaped = False
            elif char == "\\" and quote in ('"', "\x60"):
                escaped = True
            elif char == quote:
                quote = None
            continue
        if char in ('"', "“", "\x60"):
            quote = "”" if char == "“" else char
        elif char in closing:
            stack.append(closing[char])
        elif char in closing.values():
            if not stack or stack.pop() != char:
                return [value]
        elif char == ";" and not stack and value[index + 1:].strip():
            clauses.append(value[start:index + 1])
            start = index + 1
    if stack or quote is not None:
        return [value]
    return clauses + [value[start:]]


def parameter_reference(value):
    """Render native prose without guessing types, defaults or required fields."""
    lines = ["## Derived parameter reference", "",
             "Reading aid derived from the native registry parameter summary, not a JSON Schema. "
             "Alternatives and related fields stay together; types, requiredness and defaults "
             "are not inferred. See Registry metadata for the exact native text.", ""]
    if not isinstance(value, str) or not value.strip():
        return lines + ["No native parameter text available.", ""]
    rows = [(str(index), text(clause))
            for index, clause in enumerate(parameter_clauses(value), 1)]
    return lines + table(("Group", "Native parameter declaration"), rows)
