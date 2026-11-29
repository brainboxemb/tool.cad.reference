{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.finish — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.finish.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.finish.md)

[Current command](../commands/sketch.finish.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FinishResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Point/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Reading/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/Reading/properties/sketching_view ` | **Not present** | ` {"description": "Stable host Sheet tile; distinct from the drawing view owning the geometry.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |
| ` /$defs/Reading/properties/view ` | **Not present** | ` {"description": "The view it belongs to; left out for a sheet's own sketch.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
