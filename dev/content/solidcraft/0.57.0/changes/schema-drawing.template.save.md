{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "drawing.template.save — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-drawing.template.save.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/drawing.template.save.md)

[Current command](../commands/drawing.template.save.md)

## Input: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/path/description ` | ` "The file to write: a .json path, at most 4096 bytes long." ` | ` "The file to write: a .scdwgt path, at most 4096 bytes long. A .json or .scdwg path gets the\n.scdwgt file beside it with the same stem." ` |

## Output: modified

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` /properties/path/description ` | ` "The file written: always a .scdwg container." ` | ` "The file written: always a .scdwgt container." ` |
| ` /properties/renamed_from/description ` | ` "The .json path asked for, when the template went beside it as .scdwg." ` | ` "The .json or .scdwg path asked for, when the template went beside it as .scdwgt." ` |

Native metadata comparison only; runtime compatibility is not verified.
