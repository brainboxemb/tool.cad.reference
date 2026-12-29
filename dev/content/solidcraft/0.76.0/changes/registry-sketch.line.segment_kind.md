{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.line.segment_kind — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-sketch.line.segment_kind.html"
}

**Added** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.line.segment_kind.md)

## Native metadata

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "arc_tangent",
  "id": "sketch.line.segment_kind",
  "label": "Switch Line and Arc",
  "panel": "",
  "params": "kind?: line | arc (default: the other of the two) → kind?, switched? (whether the window's Line tool switched): while the window's Line tool draws a chain with its option for arcs by pointer direction on, it draws that from here on, until switched again or the chain ends; a new chain starts with lines. Never edits the design: to draw such an arc, sketch.arc.tangent with direction",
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
