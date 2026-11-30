{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "view.frame — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-view.frame.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/view.frame.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "camera",
  "id": "view.frame",
  "label": "Set View Orientation",
  "panel": "",
  "params": "set?: front|top (the principal axis nearest `camera`'s view becomes that face; the other keeps its place when it can), camera: {target, yaw, pitch, distance, fov?, roll?, up?, frame?} (the view, as ui.camera and the view commands give it); or reset?: true (back to the up axis preference). The design's standard views, Home and the orbit follow its FRONT and TOP; geometry doesn't move. Saved with the design, an undo step; the viewport turns to the face that was set → front, top (world axes) or null",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
