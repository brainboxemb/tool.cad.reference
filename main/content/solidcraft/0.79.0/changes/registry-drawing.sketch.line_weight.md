{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.sketch.line_weight — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.sketch.line_weight.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.sketch.line_weight.md)

## Native metadata

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "settings",
  "id": "drawing.sketch.line_weight",
  "label": "Sketch Line Weight",
  "panel": "",
  "params": "sketch: exact encoded sketch id in the open drawing, not being edited and not part of its sheet's format; curves?: [local curve ids] (none: the whole sketch); line: a layer's name (visible, hidden, tangent, centre, dimension, section_line, hatching, section_outline, sketch: drawn as the drawing's weight for it), a width of its own (a number of millimetres from 0.05 to 2.11, or text such as \"0.014 in\"), or null (a curve follows the sketch again, the sketch the drawing's sketch layer). A curve's own choice wins over the sketch's. → the sketch's reading. One drawing undo step, none when nothing changes.",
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
