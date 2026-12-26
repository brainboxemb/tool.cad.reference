{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.prototype.make_circular — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-form.prototype.make_circular.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.make_circular.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "pattern_circ",
  "id": "form.prototype.make_circular",
  "label": "Make Form Circular",
  "panel": "",
  "params": "sectors: 2..64; axis: 0 (X), 1 (Y), 2 (Z) of the Form, or line: X/Y/Z, construction axis, {origin?, dir} or picked edge/round face; keep?: average|sector (sector: the sector centred on sector_point, a Form point off the axis, is copied around); tolerance?: report threshold mm (0.01), only the moved and mismatched counts use it. Pairs points by the face layout, repeats them around the axis, snaps points that are their own partners onto it and keeps circular symmetry on. Refused when the layout does not repeat that many times. Unrefined Forms without Match or Surface. One undoable edit.",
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
