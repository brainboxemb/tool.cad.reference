{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "model.faces — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-model.faces.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/model.faces.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"body: name → per face: index, name (what face.delete, sheet.convert `face`, solid.shell … take in place of a point), exact, area, centroid (not always on the face), plane_normal, point (a point on the face that picks it), cylinder? ({origin, axis, radius} of a cylindrical face), surface_type (plane|cylinder|cone|sphere|torus|spline|other), cone? ({apex, axis, half_angle_deg}), sphere? ({center, radius}), torus? ({center, axis, major, minor})"
```

**0.79.0**

```json
"body: name, at?: feature id|name (as model.edges' at) → per face: index, name (what face.delete, sheet.convert `face`, solid.shell … take in place of a point), exact, area, centroid (not always on the face), plane_normal, point (a point on the face that picks it), cylinder? ({origin, axis, radius} of a cylindrical face), surface_type (plane|cylinder|cone|sphere|torus|spline|other), cone? ({apex, axis, half_angle_deg}), sphere? ({center, radius}), torus? ({center, axis, major, minor})"
```

Native metadata comparison only; runtime compatibility is not verified.
