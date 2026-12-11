{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.template.apply — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-drawing.template.apply.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.template.apply.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/SheetTemplateChange/properties/format ` | **Not present** | ` {"description": "It takes the sketches and notes of the template sheet's format, in place of its own. Not given when it doesn't.", "type": "boolean"} ` |

Native metadata comparison only; runtime compatibility is not verified.
