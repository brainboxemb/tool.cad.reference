{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "occurrence.bom_type — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-occurrence.bom_type.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/occurrence.bom_type.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bom",
  "id": "occurrence.bom_type",
  "label": "Bill of Materials Type",
  "panel": "",
  "params": "occurrence: id or name; path?: [occurrence ids] (checked when given); bom_type: normal|phantom|reference|purchased|inseparable (this occurrence counts as that type in every bill of materials, in place of its component's; an occurrence inside a subassembly belongs to its definition, so the type holds wherever the subassembly is placed) | same_as_component or null (as its component again). One undo step → occurrence, bom_type (its own, or same_as_component), effective (the type it counts as), changed",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
