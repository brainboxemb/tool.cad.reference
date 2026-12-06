{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.gdt.choices — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-drawing.gdt.choices.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.gdt.choices.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "inspect",
  "id": "drawing.gdt.choices",
  "label": "GD&T Choices",
  "panel": "",
  "params": "pick: surface (an edge or a face) | size (a size dimension); characteristic → the drawing's standard, each characteristic with why_not when the pick or standard refuses it, the options (diameter, material, projected, datums) with why_not, needs_datum, the datum letters on the drawing and the next free one. Read-only.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
