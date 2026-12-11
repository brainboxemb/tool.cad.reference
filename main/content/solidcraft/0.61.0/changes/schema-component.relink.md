{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "component.relink — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-component.relink.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.relink.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /allOf ` | **Not present** | ` [{"anyOf": [{"not": {"required": ["configuration_identity"]}}, {"properties": {"configuration": {"not": {"type": "null"}}}, "required": ["configuration"]}]}] ` |
| ` /properties/configuration_identity ` | **Not present** | ` {"default": null, "description": "The selected row's expected creation identity, or null for a legacy row.", "format": "uint64", "minimum": 0, "type": ["integer", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
