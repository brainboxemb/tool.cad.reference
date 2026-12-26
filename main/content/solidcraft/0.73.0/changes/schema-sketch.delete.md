{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.delete — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.delete.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.delete.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/preserve_projection_link/description ` | ` "Keep identifiable surviving projection edges linked. Default: false, break the remaining link." ` | ` "Keep identifiable surviving projection edges linked. Default: false, break the remaining\nlink; but true when the delete takes the last piece cut from a projected edge, so the link\nstays for its other edges." ` |

Native metadata comparison only; runtime compatibility is not verified.
