{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "material.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-material.inspect.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/material.inspect.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"material: built-in or design-owned name. Returns assigned density, default appearance, optional physical_card, validation and density comparison. Read-only; missing engineering data remains unknown and card density does not change mass"
```

**0.75.0**

```json
"material: built-in or design-owned name. Returns assigned density, default appearance, contact (friction and restitution, null when it has none), optional physical_card, validation and density comparison. Read-only; missing engineering data remains unknown and card density does not change mass"
```

Native metadata comparison only; runtime compatibility is not verified.
