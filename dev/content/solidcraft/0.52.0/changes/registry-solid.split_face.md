{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.split_face — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-solid.split_face.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/solid.split_face.md)

[Current command](../commands/solid.split_face.md)

## Registry fields

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.50.0**

```json
"faces: [[x,y,z] points on the faces to split, or face names from model.faces]; body?; and the splitting tool: plane: XY|XZ|YZ|plane name|{origin, normal} — or tool: {body, point} (a face of a body, its surface extended) — or sketch: id or name (its curves, along the sketch's normal; each curve on its own, an open one extended past its ends) and loops?: bool (default false: true joins the curves end to end first, so a closed loop cuts along itself only)"
```

**0.52.0**

```json
"faces: [[x,y,z] points on the faces to split, or face names from model.faces]; body?; and the splitting tool: plane: XY|XZ|YZ|plane name|{origin, normal} — or tool: {body, point} (a face of a body, its surface extended) — or sketch: id or name (its curves, along the sketch's normal; each curve on its own, an open one extended past its ends) and loops?: bool (default false: true joins the curves end to end first, so a closed loop cuts along itself only); with sketch also wires?: [3D curve ids] (its 3D curves instead of its planar ones, each on its own, an open one extended along its end tangents; default: the planar curves, or every 3D curve of a sketch with no planar curves) and direction?: [x,y,z] (the sweep; default: the sketch's normal for planar curves, the mean normal of the faces at each 3D curve; a direction along the face all the way along a 3D curve is refused)"
```

Native metadata comparison only; runtime compatibility is not verified.
