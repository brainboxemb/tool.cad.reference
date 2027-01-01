{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "select.same_surface — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-select.same_surface.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/select.same_surface.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "select.same_surface",
  "label": "Select Same Surface Type",
  "panel": "",
  "params": "body?: solid or surface body name, face?: face index, kind?: plane | cylinder | cone | sphere | torus | freeform (instead of face); defaults to the selected faces → selects every face of the body on the same kind of surface, as the kernel holds it, never the mesh; freeform is any surface that is none of the other five",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
