{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.move — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-solid.move.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/solid.move.md)

[Current command](../commands/solid.move.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/ConstructionRef ` | **Not present** | ` {"anyOf": [{"type": "string"}, {"format": "uint64", "minimum": 0, "type": "integer"}], "description": "A construction feature, by name or by feature id."} ` |
| ` /properties/carry ` | **Not present** | ` {"description": "Construction features (names or feature ids) moved with the bodies, such as a Center Pole\nheld by fixed points.", "items": {"$ref": "#/$defs/ConstructionRef"}, "type": ["array", "null"]} ` |
| ` /properties/leave ` | **Not present** | ` {"description": "Construction features (names or feature ids) built on the bodies but left where they are.", "items": {"$ref": "#/$defs/ConstructionRef"}, "type": ["array", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
