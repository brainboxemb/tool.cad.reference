{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "solid.dome — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-solid.dome.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/solid.dome.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "dome",
  "id": "solid.dome",
  "label": "Dome",
  "panel": "CREATE",
  "params": "face: [x,y,z] on a planar face, or a face name from model.faces; height: expr (along the face's outward normal); shape?: elliptical|spherical (default elliptical: a quarter ellipse, on a circle a half ellipsoid; spherical: the sphere through the rim and the apex, on a circle); reverse?: bool (cut into the body: not supported yet, refused); body? (the face's body when the name alone does not say)",
  "shortcut": null,
  "tab": "SOLID"
}
```

Native metadata comparison only; runtime compatibility is not verified.
