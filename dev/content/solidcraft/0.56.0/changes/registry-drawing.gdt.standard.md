{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.gdt.standard — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-drawing.gdt.standard.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.gdt.standard.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.gdt.standard",
  "label": "Set GD&T Standard",
  "panel": "",
  "params": "standard: iso|asme → the drawing's GD&T standard, saved with it, and needs_attention: frames it refuses (concentricity and symmetry are ISO only). Unset, a drawing on an ISO 216 A-size first sheet reads as ISO, any other as ASME. One undo step if changed.",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
