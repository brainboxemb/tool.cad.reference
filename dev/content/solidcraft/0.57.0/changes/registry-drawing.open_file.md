{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "drawing.open_file — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-drawing.open_file.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.open_file.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "open",
  "id": "drawing.open_file",
  "label": "Open Drawing File",
  "panel": "",
  "params": "path: a .scdwg drawing file of this design → {path, drawing: its id, now the drawing open, name, design: the design file it draws}. The drawing joins this design and opens; saving the design writes it back to its own file and leaves it out of the design's. The design must be saved: a drawing file names the design file it draws, and that must be this one (doc.open with the drawing file opens the design it draws first).",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
