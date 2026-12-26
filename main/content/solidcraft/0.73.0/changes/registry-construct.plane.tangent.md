{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "construct.plane.tangent — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-construct.plane.tangent.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.plane.tangent.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Construct", "in_menu": true, "label": "Tangent Plane", "tab": "Model"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"face: ref (any face: a cylinder, cone, sphere or torus, or another curved face such as a loft's, a sweep's or a patch's); at?: [x,y,z] where it touches (the point of the face nearest it; default: the face pick); reference?: plane or planar face ref (on a cylinder, cone, sphere or torus only: the plane touches where the face turns towards it: parallel to it, on the side of `at`); angle?: expr (with reference, default 0 deg: turned that far about the face's axis; not on a sphere); name?"
```

**0.73.0**

```json
"face: ref (any face: a cylinder, cone, sphere or torus, or another curved face such as a loft's, a sweep's or a patch's); at?: [x,y,z] where it touches (the point of the face nearest it; default: the face pick; with `point`, only kept as the face pick); reference?: plane or planar face ref (on a cylinder, cone, sphere or torus only: the plane touches where the face turns towards it: parallel to it, on the side of `at`); angle?: expr (with reference, default 0 deg: turned that far about the face's axis; not on a sphere); point?: point ref (a construction point, sketch point or vertex, found again on each change: the plane touches where it is, on the face or a face joined smoothly to it, so it follows the point round a smooth side; a point off those faces is refused; not with reference); reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name?"
```

Native metadata comparison only; runtime compatibility is not verified.
