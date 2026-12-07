{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "inspect.control_net — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-inspect.control_net.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.control_net.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "spline_cv",
  "id": "inspect.control_net",
  "label": "Control Net Analysis",
  "panel": "INSPECT",
  "params": "faces: [[x,y,z]…] points on faces of visible bodies (1…100); show?: {points?: true (a marker at each control point), polygon?: true (the lines joining neighbouring control points along u and v)}; add?: true keeps the nets already shown; clear?: true turns the analysis off. → nets: [{body, face, face_name, count {u,v}, degree {u,v}, drawn_points, drawn_segments}] every net shown; the viewport draws them over the model. Each face must lie on a B-spline surface of its own (a trimmed face shows its whole surface's net)",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

Native metadata comparison only; runtime compatibility is not verified.
