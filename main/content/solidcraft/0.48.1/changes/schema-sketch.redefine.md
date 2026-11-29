{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.redefine — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.redefine.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.redefine.md)

[Current command](../commands/sketch.redefine.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/RedefineAttachment/description ` | `` "How a redefined sketch is attached to its plane: `exact_face` (to a face of a body, which it\nfollows), `sheet_face` (to a face of a sheet part) or `fixed` (where it is: an origin,\nconstruction or explicit plane)." `` | `` "How a redefined sketch is attached to its plane: `exact_face` (to a face of a body, which it\nfollows) or `fixed` (where it is: an origin, construction or explicit plane)." `` |
| ` /$defs/RedefineAttachment/enum ` | ` ["exact_face", "sheet_face", "fixed"] ` | ` ["exact_face", "fixed"] ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
