{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parameters.complete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-parameters.complete.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/parameters.complete.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/include_groups ` | **Not present** | ` {"description": "Include navigable namespace prefixes with a trailing dot. Off by default.", "type": ["boolean", "null"]} ` |
| ` /properties/prefix/description ` | ` "The text before the cursor; the word being typed is its trailing letters, digits and\nunderscores. Default: empty, which lists every parameter, function and constant." ` | ` "Text before the cursor, including a partial qualified parameter name." ` |

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/Completion/properties/text/description ` | `` "The text to insert: a parameter's name, a function's name and `(`, a constant or a unit." `` | `` "A full name, a namespace prefix ending in a dot, a function and `(`, a constant or a unit." `` |
| ` /$defs/CompletionKind/enum ` | ` ["parameter", "function", "unit", "constant"] ` | ` ["group", "parameter", "function", "unit", "constant"] ` |

Native metadata comparison only; runtime compatibility is not verified.
