{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.view.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.view.inspect.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/drawing.view.inspect.md)

[Current command](../commands/drawing.view.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/ChoicesResult/properties/scale/description ` | ` "ISO 5455's preset scales, largest first." ` | ` "The preset scales, largest first: ISO 5455's, with 1.5:1, 1:3, 1:4, 1:6 and 1:8." ` |
| ` /properties/rotation ` | **Not present** | ` {"description": "How far it is turned on its sheet about its centre, in degrees anticlockwise: 0 unturned.", "format": "double", "type": "number"} ` |
| ` /required ` | ` ["view", "sheet", "kind", "source", "direction", "place", "settings", "bodies", "reference_shown_percent", "boundary_mm", "extents", "dimensions", "balloons", "choices"] ` | ` ["view", "sheet", "kind", "source", "direction", "place", "settings", "bodies", "reference_shown_percent", "rotation", "boundary_mm", "extents", "dimensions", "balloons", "choices"] ` |

Native metadata comparison only; runtime compatibility is not verified.
