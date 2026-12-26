{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "material.assign — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-material.assign.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/material.assign.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Materials", "in_menu": false, "label": "Material", "tab": "Manage"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"bodies: [names]; material: name (Steel, Aluminum, ABS Plastic, …, or one made with material.create; `material.list`)"
```

**0.73.0**

```json
"bodies: [names]; material: name (Steel, Aluminum, ABS Plastic, …, or one made with material.create; `material.list`) | entry: a library entry's id (library.entry.list), copied into the design with its receipt in the same undo step (an old built-in material is named, not copied) → entry?, reused?"
```

Native metadata comparison only; runtime compatibility is not verified.
