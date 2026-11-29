{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.template.save — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.template.save.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.template.save.md)

[Current command](../commands/drawing.template.save.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/path/description ` | ` "The file written." ` | ` "The file written: always a .scdwg container." ` |
| ` /properties/renamed_from ` | **Not present** | ` {"description": "The .json path asked for, when the template went beside it as .scdwg.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
