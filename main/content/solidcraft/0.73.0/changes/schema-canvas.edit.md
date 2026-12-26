{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "canvas.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-canvas.edit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/canvas.edit.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/height ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/CanvasWidth"}, {"type": "null"}], "description": "Its new explicit height, in mm (above 0, below 1e7), for non-uniform stretching; or `null`\nto clear it so the height follows the image's aspect again."} `` |
| ` /properties/width/description ` | ` "Its new width, in mm (above 0, below 1e7); its height follows the image." ` | `` "Its new width, in mm (above 0, below 1e7); its height follows the image unless `height` is set." `` |

Native metadata comparison only; runtime compatibility is not verified.
