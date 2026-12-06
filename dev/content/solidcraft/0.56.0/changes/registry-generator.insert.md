{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "generator.insert — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-generator.insert.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/generator.insert.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "component",
  "id": "generator.insert",
  "label": "Insert Part From Ordering Code",
  "panel": "",
  "params": "generator: an installed package's id or its folder; code?: the ordering code, or parameters?: field values as generator.parse gives them; placement?: {parent, translate, axis, angle, origin, matrix, to_matrix, tolerance} as component.insert_design takes them → generator, code, component, occurrence?, configuration?, parameters, description?, provenance?, warnings, bodies, volume_mm3?, bbox_mm? [x, y, z], faces?. A new component linked to the generator's parametric design, built with the code's configuration row and parameters, its part number the printed code; one undo step. component.set_link_parameters changes its values later. A refused code is an error and leaves the design as it was",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
