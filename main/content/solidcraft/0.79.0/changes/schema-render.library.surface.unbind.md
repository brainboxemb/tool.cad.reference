{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "render.library.surface.unbind — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-render.library.surface.unbind.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/render.library.surface.unbind.md)

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /description ` | `` "What `render.library.surface.bind` and `render.library.surface.unbind` return." `` | `` "What `render.library.surface.unbind` returns: `SurfaceBindingSaved` and whether anything was\nremoved, as `render.optics.unbind` says it." `` |
| ` /properties/removed ` | **Not present** | `` {"description": "Whether the body had a surface binding to remove. With no `set` patch, `false` leaves the\nsetup as it was; a `set` patch is saved either way.", "type": "boolean"} `` |
| ` /required ` | ` ["name", "setup", "mapping_space", "geometry_and_physical_materials_unchanged"] ` | ` ["name", "setup", "removed", "mapping_space", "geometry_and_physical_materials_unchanged"] ` |
| ` /title ` | ` "SurfaceBindingSaved" ` | ` "SurfaceBindingRemoved" ` |

Native metadata comparison only; runtime compatibility is not verified.
