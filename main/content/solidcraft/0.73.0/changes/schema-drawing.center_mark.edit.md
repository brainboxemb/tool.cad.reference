{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.center_mark.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.center_mark.edit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.center_mark.edit.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DrawingCentreMarkArm ` | **Not present** | ` {"description": "A centre mark's arm, out from its centre along the sheet's axes", "enum": ["+x", "+y", "-x", "-y"], "type": "string"} ` |
| ` /properties/end ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/DrawingCentreMarkArm"}, {"type": "null"}], "description": "The one arm to set, as a drag on its end does; with none, every arm."} ` |

Native metadata comparison only; runtime compatibility is not verified.
