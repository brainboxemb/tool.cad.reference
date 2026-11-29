{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "model.faces — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-model.faces.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/model.faces.md)

[Current command](../commands/model.faces.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.45.0**

```json
"body: name → per face: index, name (what face.delete, sheet.convert `face`, solid.shell … take in place of a point), exact, area, centroid (not always on the face), plane_normal, point (a point on the face that picks it), cylinder? ({origin, axis, radius} of a cylindrical face), sheet_face? (a flat-model sheet's face: `sheet:<body>:<panel>:<side>`, side top | bottom | rim.<edge> | bend.inner | bend.outer; taken wherever a face name is; a sheet made from surfaces has none: its faces' names are the model's, after what made each)"
```

**0.48.1**

```json
"body: name → per face: index, name (what face.delete, sheet.convert `face`, solid.shell … take in place of a point), exact, area, centroid (not always on the face), plane_normal, point (a point on the face that picks it), cylinder? ({origin, axis, radius} of a cylindrical face)"
```

Native metadata comparison only; runtime compatibility is not verified.
