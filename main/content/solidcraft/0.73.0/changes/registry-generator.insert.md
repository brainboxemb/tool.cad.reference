{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "generator.insert — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-generator.insert.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/generator.insert.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Library", "in_menu": true, "label": "Insert Part From Ordering Code", "tab": "Insert"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"generator: an installed package's id or its folder; code?: the ordering code, or parameters?: field values as generator.parse gives them; placement?: {parent, translate, axis, angle, origin, matrix, to_matrix, tolerance} as component.insert_design takes them → generator, code, component, occurrence?, configuration?, parameters, description?, provenance?, warnings, bodies, volume_mm3?, bbox_mm? [x, y, z], faces?. A new component linked to the generator's parametric design, built with the code's configuration row and parameters, its part number the printed code; one undo step. component.set_link_parameters changes its values later. A refused code is an error and leaves the design as it was"
```

**0.73.0**

```json
"generator?: an installed package's id or its folder (omit with code to pick the installed generator whose prefixes match it); code?: the ordering code, or parameters?: field values as generator.parse gives them; placement?: {parent, translate, axis, angle, origin, matrix, to_matrix, tolerance} as component.insert_design takes them → generator, code, component, occurrence?, configuration?, parameters, description?, provenance?, warnings, bodies, volume_mm3?, bbox_mm? [x, y, z], faces?. A new component linked to the generator's parametric design, built with the code's configuration row and parameters, its part number the printed code; one undo step. component.set_link_parameters changes its values later. A refused code is an error and leaves the design as it was"
```

Native metadata comparison only; runtime compatibility is not verified.
