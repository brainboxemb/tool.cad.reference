{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "form.prototype.make_symmetric — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-form.prototype.make_symmetric.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.make_symmetric.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "mirror",
  "id": "form.prototype.make_symmetric",
  "label": "Make Form Symmetric",
  "panel": "",
  "params": "axis: 0 (YZ), 1 (XZ), 2 (XY) of the Form, or plane: origin plane, construction plane, {origin?, normal} or picked planar face; keep?: positive|negative|average (positive: the normal's side); tolerance?: report threshold mm (0.01), only the moved and mismatched counts use it. Pairs controls by the face layout, mirrors the kept side, snaps self-paired controls onto the plane and turns symmetry on. Refused when the layout is not mirrored. Unrefined Forms without Match or Surface. One undoable edit.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
