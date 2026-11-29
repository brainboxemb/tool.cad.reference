{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.49.0",
  "title": "sketch.export_svg — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.49.0/changes/registry-sketch.export_svg.html"
}

**Added** · 0.48.1 → 0.49.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.export_svg.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "svg",
  "id": "sketch.export_svg",
  "label": "Save As SVG",
  "panel": "",
  "params": "sketch?: id|name (default active); path?: file to write (else the SVG text is returned); units?: \"mm\" | \"cm\" | \"in\" | \"inch\" (default mm). The file's width and height carry the unit and its viewBox is the same size without one, so it opens 1:1; the Y axis points down as SVG has it, so the picture is the sketch as seen. Each closed profile is one closed path with its holes as sub-paths; circles, arcs and lines stay themselves and other curves are line segments; construction curves are left out",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
