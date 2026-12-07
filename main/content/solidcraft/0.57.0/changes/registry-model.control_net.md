{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "model.control_net — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-model.control_net.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/model.control_net.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "spline_cv",
  "id": "model.control_net",
  "label": "Read Control Net",
  "panel": "",
  "params": "face: [x,y,z] a point on the face | {\"name\": face name from model.faces} | {\"index\": k} (needs `body`); body?: name (narrows a point or a name to its faces); frame?: world (default: where the body is placed) | component (the body's own component's frame). → the control net of the B-spline surface the face lies on: version, body, face, face_name, frame, surface (spline|rational_spline), trimmed (the face is less than its whole surface; the net is the whole surface's), same_sense (the face's outward normal is ∂S/∂u × ∂S/∂v), degree {u,v}, count {u,v}, knots {u,v}, distinct_knots {u,v: [{value, multiplicity}]}, clamped {u,v}, periodic {u,v}, domain {u,v: [start, end]}, control_points[i][j] (i the u index, j the v index; mm), weights (laid out as control_points; null unless rational), ties ([[i,j]…] groups of points that are one point) and editable {ok, reason?: trimmed|periodic|unclamped}. A face on a plane, an analytic surface, a blend or a sweep has no control net and is refused, naming its surface",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
