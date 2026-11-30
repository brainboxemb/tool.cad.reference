{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "surface.morph — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-surface.morph.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.morph.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_morph",
  "id": "surface.morph",
  "label": "Morph",
  "panel": "MODIFY",
  "params": "body: solid or surface body name; faces?: [[x,y,z]] (optional points on specific faces, default: whole body); base: body name carrying the base reference surface; base_face?: [x,y,z]; control: body name carrying the target reference surface; control_face?: [x,y,z]; projection?: normal|direction (default normal); direction?: [dx,dy,dz]; map_mode?: normal_to_normal|translate (default normal_to_normal); scale?: number or expr (default 1); tolerance?: length or expr (default 0.01 mm); flip_u?: bool; flip_v?: bool; swap_uv?: bool; keep_original?: bool",
  "shortcut": null,
  "tab": "SURFACE"
}
```

Native metadata comparison only; runtime compatibility is not verified.
