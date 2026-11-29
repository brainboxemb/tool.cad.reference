{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.create3d — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/registry-sketch.create3d.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.create3d.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sketch3d",
  "id": "sketch.create3d",
  "label": "3D Sketch",
  "panel": "",
  "params": "name?; view?: open Model view id (defaults to focused or most recent Model). Starts a 3D sketch with no plane to choose: a new sketch with 3D Sketch on, opened for editing, so sketch.line3d, sketch.spline3d, sketch.arc3d and sketch.point3d draw in it at once. It rests on the active component's XY origin plane and its curves may leave that plane. One undo step",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
