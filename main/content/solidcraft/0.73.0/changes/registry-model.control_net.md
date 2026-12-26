{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "model.control_net — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-model.control_net.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/model.control_net.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"face: [x,y,z] a point on the face | {\"name\": face name from model.faces} | {\"index\": k} (needs `body`); body?: name (narrows a point or a name to its faces); frame?: world (default: where the body is placed) | component (the body's own component's frame). → the control net of the B-spline surface the face lies on: version, body, face, face_name, frame, surface (spline|rational_spline), trimmed (the face is less than its whole surface; the net is the whole surface's), same_sense (the face's outward normal is ∂S/∂u × ∂S/∂v), degree {u,v}, count {u,v}, knots {u,v}, distinct_knots {u,v: [{value, multiplicity}]}, clamped {u,v}, periodic {u,v}, domain {u,v: [start, end]}, control_points[i][j] (i the u index, j the v index; mm), weights (laid out as control_points; null unless rational), ties ([[i,j]…] groups of points that are one point) and editable {ok, reason?: trimmed|periodic|unclamped}. A face on a plane, an analytic surface, a blend or a sweep has no control net and is refused, naming its surface"
```

**0.73.0**

```json
"face: [x,y,z] a point on the face | {\"name\": face name from model.faces} | {\"index\": k} (needs `body`); body?: name (narrows a point or a name to its faces); frame?: world (default: where the body is placed) | component (the body's own component's frame). → the control net of the B-spline surface the face lies on: version, body, face, face_name, frame, surface (spline|rational_spline), trimmed (the face is less than its whole surface; the net is the whole surface's), same_sense (the face's outward normal is ∂S/∂u × ∂S/∂v), degree {u,v}, count {u,v}, knots {u,v}, distinct_knots {u,v: [{value, multiplicity}]}, clamped {u,v}, periodic {u,v}, domain {u,v: [start, end]}, control_points[i][j] (i the u index, j the v index; mm), weights (laid out as control_points; null unless rational), ties ([[i,j]…] groups of points that are one point) and editable {ok, reason?: trimmed|periodic|unclamped}. A face on a plane, an analytic surface, a blend or a sweep has no control net and is refused, naming its surface; edit?: true reads the net surface.edit_face moves instead, an analytic face's exact NURBS form (same_sense null)"
```

Native metadata comparison only; runtime compatibility is not verified.
