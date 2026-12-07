{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "drawing.view.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-drawing.view.edit.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/drawing.view.edit.md)

[Current command](../commands/drawing.view.edit.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /$defs/ViewSet/properties/overlays ` | **Not present** | ` {"description": "The other positions of its assembly it draws over its own, in phantom lines.", "items": {"$ref": "#/$defs/ViewPose"}, "type": ["array", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
