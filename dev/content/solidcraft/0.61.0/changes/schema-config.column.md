{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "config.column — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-config.column.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.column.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/FeatureKey ` | **Not present** | ` {"anyOf": [{"type": "string"}, {"minimum": 0, "type": "integer"}], "description": "A feature's name or id."} ` |
| ` /properties/feature/$ref ` | **Not present** | ` "#/$defs/FeatureKey" ` |
| ` /properties/feature/description ` | ` "A feature, by name: whether each row suppresses it." ` | ` "A feature, by name or id (a name two features share is refused): whether each row suppresses it." ` |
| ` /properties/feature/type ` | ` "string" ` | **Not present** |

Native metadata comparison only; runtime compatibility is not verified.
