{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "component.insert_design — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-component.insert_design.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.insert_design.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /allOf ` | **Not present** | ` [{"anyOf": [{"not": {"required": ["configuration_identity"]}}, {"properties": {"configuration": {"not": {"type": "null"}}}, "required": ["configuration"]}]}] ` |
| ` /properties/configuration_identity ` | See value pair 2 | See value pair 2 |

#### Value pair 2: ` /properties/configuration_identity `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "default": null,
  "description": "Expected creation identity of the selected configuration. An unsigned integer must\nmatch its identity; null requires a legacy row without one. Omitted does not check.\nRequires an explicit, non-null `configuration`.",
  "format": "uint64",
  "minimum": 0,
  "type": [
    "integer",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
