{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "inspect.face_kernel_info — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-inspect.face_kernel_info.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.face_kernel_info.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "inspect.face_kernel_info",
  "label": "Face Kernel Info",
  "panel": "",
  "params": "body: name; face: model.faces index → kind (plane|plane_through|cylinder|cone|sphere|ball_patch|torus|spline|nurbs|revolution|blend|sweep|mesh|other: the label the kernel stores), blend?, profile?, nurbs_form, net? ({degree, points, knots, rational}), forward, loops, edges, seam_edges, vertices, edge_curves [{curve, count}], domain, tolerance, area, cylinder?/cone?/sphere?/torus?, made_by and body_built_by ({id, name, ms}: the feature's build time; the kernel keeps none per face)",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
