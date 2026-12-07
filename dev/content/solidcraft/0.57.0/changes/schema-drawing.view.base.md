{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "drawing.view.base — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-drawing.view.base.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/drawing.view.base.md)

[Current command](../commands/drawing.view.base.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/overlays ` | **Not present** | ` {"description": "The other positions of its assembly it draws over its own, in phantom lines (none when not given).", "items": {"$ref": "#/$defs/ViewPose"}, "type": "array"} ` |

Native metadata comparison only; runtime compatibility is not verified.
