{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "component.metadata — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-component.metadata.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/component.metadata.md)

[Current command](../commands/component.metadata.md)

## Registry fields

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.50.0**

```json
"component: id or name (0 or \"root\": the design's own properties) → component, name, part_number, description, revision, material (its static material or null), finish (or null), bom_type, bom_quantity (or null) and virtual (components only), metadata (as saved, other tools' keys too), properties: {name: text}"
```

**0.52.0**

```json
"component: id or name (0 or \"root\": the design's own properties) → component, name, part_number, description, revision, material (its static material or null), finish (or null), bom_type, bom_quantity (or null) and virtual (components only), metadata (as saved, other tools' keys too), properties: {name: text} (authored values), name_split?: the component's rule for drawing properties"
```

Native metadata comparison only; runtime compatibility is not verified.
