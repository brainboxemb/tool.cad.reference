{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "plugin.grants — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-plugin.grants.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/plugin.grants.md)

[Current command](../commands/plugin.grants.md)

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FileGrant/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/StoredGrant/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/StoredGrant/properties/fuel ` | **Not present** | `` {"description": "Fuel approved above Max plugin fuel for this exact package, up to `MAX_APPROVED_FUEL`.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
