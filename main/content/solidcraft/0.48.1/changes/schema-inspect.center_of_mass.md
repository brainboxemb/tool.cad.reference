{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "inspect.center_of_mass — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-inspect.center_of_mass.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/inspect.center_of_mass.md)

[Current command](../commands/inspect.center_of_mass.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/BodyCenter/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/SkippedBody/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
