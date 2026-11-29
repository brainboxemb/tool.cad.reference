{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sheet.measure_body — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-sheet.measure_body.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/sheet.measure_body.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "sheet.measure_body",
  "label": "Measure Sheet Metal Body",
  "panel": "",
  "params": "body; face? (as sheet.recognize) → thickness_mm (the body's own), bend_radii_mm (the inside radius of each bend modelled with its radius) and surface (a point on a face of the side that is the sheet's surface); a body of no one even thickness is refused, naming its thicknesses",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
