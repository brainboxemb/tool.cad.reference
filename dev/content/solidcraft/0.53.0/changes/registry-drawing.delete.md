{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "drawing.delete — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-drawing.delete.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/drawing.delete.md)

[Current command](../commands/drawing.delete.md)

## Registry fields

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` params ` | ` "drawing: id → deleted: its id; closed when it was open (one undo step of the model)" ` | ` "drawing: id or name (one only one drawing has) → deleted: its id; closed when it was open (one undo step of the model)" ` |

Native metadata comparison only; runtime compatibility is not verified.
