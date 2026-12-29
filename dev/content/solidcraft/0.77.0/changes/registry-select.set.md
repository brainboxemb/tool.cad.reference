{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "select.set — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/registry-select.set.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/select.set.md)

## Registry fields

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.76.0**

```json
"items: [{type: body|edge|face|feature|sketch_curve|sketch_point|profile, …} or {type: joint_origin, name} or {type: cut_face, body, plane: id of a plane of the section on show, point} or {type: drawing, drawing, object: ids of the drawing open and of a selectable object (including a placed image or a revision tag) of it}], add?: bool; face/edge: body plus point [x,y,z] in world mm or index (both also accepted); a point uses Measure's pick tolerance, an index supplies a point on the item; invalid partial picks leave the selection unchanged"
```

**0.77.0**

```json
"items: [{type: body|edge|face|feature|sketch_curve|sketch_point|profile, …} or {type: joint_origin, name} or {type: cut_face|cut_edge|cut_vertex, body, plane: id of a plane of the section on show, point} or {type: drawing, drawing, object: ids of the drawing open and of a selectable object (including a placed image or a revision tag) of it}], add?: bool; face/edge: body plus point [x,y,z] in world mm or index (both also accepted); a point uses Measure's pick tolerance, an index supplies a point on the item; invalid partial picks leave the selection unchanged"
```

Native metadata comparison only; runtime compatibility is not verified.
