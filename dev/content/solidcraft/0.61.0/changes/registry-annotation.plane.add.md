{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "annotation.plane.add — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-annotation.plane.add.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.plane.add.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "plane",
  "id": "annotation.plane.add",
  "label": "Add Annotation Plane",
  "panel": "",
  "params": "component?: id (default 0, the root); name?; on: {plane: \"XY\"|\"XZ\"|\"YZ\"|a construction plane's name} | {view: front|back|top|bottom|right|left} (a fixed plane square to that view, through the origin, Z up) | {face: a planar face} (by persistent name; the plane follows it); offset_mm? along its normal → the plane. A Browser item, not a timeline feature: it never rebuilds anything. One undo step.",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
