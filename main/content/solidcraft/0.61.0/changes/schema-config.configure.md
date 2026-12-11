{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "config.configure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-config.configure.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/config.configure.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/FeatureKey ` | **Not present** | ` {"anyOf": [{"type": "string"}, {"minimum": 0, "type": "integer"}], "description": "A feature's name or id."} ` |
| ` /properties/features/anyOf ` | ` [{"$ref": "#/$defs/NameList"}, {"type": "null"}] ` | ` [{"$ref": "#/$defs/FeatureKey"}, {"items": {"$ref": "#/$defs/FeatureKey"}, "maxItems": 10000, "type": "array"}] ` |
| ` /properties/features/description ` | ` "Features whose suppression to configure, by name." ` | ` "Features whose suppression to configure, each by name or id (a name two features share is\nrefused)." ` |

Native metadata comparison only; runtime compatibility is not verified.
