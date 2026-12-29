{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.arc3d — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-sketch.arc3d.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.arc3d.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/DrawId ` | **Not present** | `` {"description": "An id for the new geometry, such as \"base\". It may not hold `\|`, `,`, `~`, `#` or `]`, which a face name made from it would read as its own.", "type": "string"} `` |
| ` /properties/id ` | **Not present** | `` {"$ref": "#/$defs/DrawId", "description": "Optional name for the arc, unique within this sketch. The same 512-byte limit and\ncharacter restrictions apply as for `sketch.line3d`."} `` |

Native metadata comparison only; runtime compatibility is not verified.
