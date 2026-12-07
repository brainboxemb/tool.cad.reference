{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "drawing.save_file — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-drawing.save_file.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.save_file.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "save",
  "id": "drawing.save_file",
  "label": "Save Drawing to File",
  "panel": "",
  "params": "path: a .scdwg file; drawing?: id or name (default: the drawing open) → {path, bytes, drawing, design: the design file it draws, moved_out?: true when it was in the design's own file, which keeps it until the design is saved again}. Writes the drawing as a drawing file of its own beside the design it draws, and keeps it there: later saves of the design write it to that file and leave it out of the design's. The design must be saved first, as the drawing file names it.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
