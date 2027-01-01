{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.center_marks.from_holes — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-drawing.center_marks.from_holes.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.center_marks.from_holes.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/from_centre ` | **Not present** | ` {"default": false, "description": "Start a pitch circle's radial centre lines at the circle's centre, out through each hole,\ninstead of drawing them across the holes alone. One or two holes make no such lines.", "type": "boolean"} ` |

Native metadata comparison only; runtime compatibility is not verified.
