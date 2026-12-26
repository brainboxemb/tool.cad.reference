{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.center_line.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.center_line.edit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.center_line.edit.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/DrawingCentreLineEnd ` | **Not present** | ` {"description": "A centre line's end: past point a or past point b", "enum": ["a", "b"], "type": "string"} ` |
| ` /properties/end ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/DrawingCentreLineEnd"}, {"type": "null"}], "description": "The one end to set, as a drag on it does; with none, both."} ` |

Native metadata comparison only; runtime compatibility is not verified.
