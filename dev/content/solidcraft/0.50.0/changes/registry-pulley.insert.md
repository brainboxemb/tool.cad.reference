{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "pulley.insert — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-pulley.insert.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/pulley.insert.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "gear",
  "id": "pulley.insert",
  "label": "Insert Pulley",
  "panel": "",
  "params": "profile (gt2: 2 mm pitch | htd3m | htd5m), teeth (10..200: the grooves), belt_width? (mm, 1..100, default 6 for gt2, 9 for htd3m, 15 for htd5m; the toothed part is 1 mm wider so the belt runs free), flanges? (bool, default true: a flange at each end), bore_diameter? (mm: an axle hole; none without it), bore_offset? (mm: the hole's centre along +X), name? → component, occurrence, name, pitch_diameter, outside_diameter, width (mm, flanges included)",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
