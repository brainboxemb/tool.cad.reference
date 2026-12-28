{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "annotation.check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-annotation.check.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.check.md)

## Output: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/CheckFinding/properties/plane/description ` | ` "The plane it is on (none for a bend note on no plane)." ` | ` "The plane it is on (none for a bend note on no plane, or a dimension of an ordinary sketch)." ` |
| ` /$defs/CheckFinding/properties/sketch ` | **Not present** | ` {"description": "The sketch it is in, for a dimension of an ordinary sketch.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
