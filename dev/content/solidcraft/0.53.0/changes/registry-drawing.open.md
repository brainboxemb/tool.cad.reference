{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "drawing.open — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-drawing.open.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/drawing.open.md)

[Current command](../commands/drawing.open.md)

## Registry fields

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` params ` | ` "drawing: id (from drawing.list) → as drawing.inspect. The drawing commands then change it; the model's wait until drawing.close" ` | ` "drawing: id (from drawing.list) or name (one only one drawing has) → as drawing.inspect. The drawing commands then change it; the model's wait until drawing.close" ` |

Native metadata comparison only; runtime compatibility is not verified.
