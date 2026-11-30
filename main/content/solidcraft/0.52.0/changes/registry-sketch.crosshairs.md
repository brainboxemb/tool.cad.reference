{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sketch.crosshairs — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-sketch.crosshairs.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.crosshairs.md)

## Native metadata

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "construction_line",
  "id": "sketch.crosshairs",
  "label": "Coordinate Crosshairs",
  "panel": "CREATE",
  "params": "sketch?: the sketch (default: the one being edited). Adds an infinite horizontal and an infinite vertical construction line              through the sketch's origin, both fixed, so they add no degrees of freedom: references to dimension and constrain to. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "shortcut": null,
  "tab": "SKETCH"
}
```

Native metadata comparison only; runtime compatibility is not verified.
