{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sheet.hardware — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-sheet.hardware.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/sheet.hardware.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "press_in_hardware",
  "id": "sheet.hardware",
  "label": "Press-in Hardware",
  "panel": "CREATE",
  "params": "kind: nut|flush_nut|stud|standoff; thread: \"M3\" (ISO metric coarse; the sizes each kind has are in docs/hardware-catalogue.md); length?: expr (stud and standoff: required; a nut takes none); diameter?: expr (the mounting hole: the table's size to 0.08 mm over it; default the table's); sketch + points? (the holes' centres, as solid.hole), single?, flip? | position: [x,y,z] on the sheet's face; direction?; targets?; name? - cuts the mounting hole of press-in hardware (a plain through hole, in the folded part, the flat pattern and the DXF) and records the hardware on it: kind, thread, length and part (e.g. nut.m3). A sheet thinner than the hardware's minimum is refused; a centre nearer an edge, a cut-out or a bend than its minimum is a warning (the hole is still cut). Redefine the hole with this command, not solid.hole",
  "shortcut": null,
  "tab": "SHEET METAL"
}
```

Native metadata comparison only; runtime compatibility is not verified.
