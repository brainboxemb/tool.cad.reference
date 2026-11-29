{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "sketch.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-sketch.edit.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/sketch.edit.md)

[Current command](../commands/sketch.edit.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/view ` | **Not present** | ` {"default": null, "description": "Open Model view to edit in; defaults to the focused or most recent Model view.", "format": "uint64", "maximum": 9007199254740992, "minimum": 1, "type": ["integer", "null"]} ` |

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/sketching_view ` | **Not present** | ` {"format": "uint64", "minimum": 0, "type": "integer"} ` |
| ` /required ` | ` ["sketch", "name"] ` | ` ["sketching_view", "sketch", "name"] ` |

Native metadata comparison only; runtime compatibility is not verified.
