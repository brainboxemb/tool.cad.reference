{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "material.properties.validate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-material.properties.validate.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/material.properties.validate.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Materials", "in_menu": true, "label": "Validate Physical Material Data", "tab": "Manage"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"card: schema_version 1 engineering material card in SI units. Returns numerical consistency, derived isotropic moduli, missing conditions and sources needing review. Read-only; does not assign/save properties or provide an analysis solver. See docs/physical-material-cards.md"
```

**0.73.0**

```json
"card: schema_version 1, 2, 3 or 4 engineering material card in SI units. Returns numerical consistency, derived isotropic moduli, missing conditions, properties without a basis and sources needing review. Read-only; does not assign/save properties or provide an analysis solver. See docs/physical-material-cards.md"
```

Native metadata comparison only; runtime compatibility is not verified.
