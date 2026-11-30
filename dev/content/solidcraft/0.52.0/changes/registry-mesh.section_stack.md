{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "mesh.section_stack — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-mesh.section_stack.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/mesh.section_stack.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "fit_section",
  "id": "mesh.section_stack",
  "label": "Section Stack",
  "panel": "",
  "params": "body?: mesh body name (default: the selected mesh body); plane: as sketch.create's plane; spacing: length expression (> 0); from?, to?: length expressions, distances along the plane's normal (default: the body's reach along it); max_sections?: 1…1000 (default 100); extrude?: bool (default false: extrude each section's material to the next plane, each slab a body of its own); name? (default \"Section\"): a sketch of fitted lines, arcs and circles on each plane that meets the mesh, in one timeline folder, as one undo step → sketches, planes, empty, slabs, bodies, skipped?, group",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
