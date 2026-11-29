{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "drawing.view.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-drawing.view.inspect.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/drawing.view.inspect.md)

[Current command](../commands/drawing.view.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/centre_lines ` | **Not present** | ` {"description": "Its manual centre lines, in id order; absent when there are none.", "items": {"type": "string"}, "type": "array"} ` |
| ` /properties/centre_marks ` | **Not present** | ` {"description": "Its manual centre marks, in id order; absent when there are none.", "items": {"type": "string"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
