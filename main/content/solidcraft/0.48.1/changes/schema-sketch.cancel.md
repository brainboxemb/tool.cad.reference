{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.cancel — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.cancel.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.cancel.md)

[Current command](../commands/sketch.cancel.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/CancelResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Cancelled/description ` | ` "The sheet Cancel reply names its exact drawing, sheet and sketch by encoded ids." ` | ` "The sheet Cancel reply names its exact drawing, sheet, view (a view's sketch only) and sketch\nby encoded ids." ` |
| ` /$defs/Cancelled/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Cancelled/properties/view ` | **Not present** | ` {"type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
