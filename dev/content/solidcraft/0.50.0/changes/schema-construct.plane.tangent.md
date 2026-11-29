{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "construct.plane.tangent — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-construct.plane.tangent.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/construct.plane.tangent.md)

[Current command](../commands/construct.plane.tangent.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /properties/face/description ` | See value pair 1 | See value pair 1 |
| ` /properties/reference/description ` | `` "A plane or planar face to line the plane up with: it touches where the face turns\ntowards the reference, parallel to it, on the side of `at`." `` | `` "A plane or planar face to line the plane up with: it touches where the face turns\ntowards the reference, parallel to it, on the side of `at`. On a planar, cylindrical,\nconical, spherical or toroidal face only." `` |

#### Value pair 1: ` /properties/face/description `

**0.49.0**

```json
"The face: a plane, or a planar, cylindrical, conical, spherical or toroidal face."
```

**0.50.0**

```json
"The face: a plane or any face of a body. On a cylindrical, conical, spherical or toroidal\nface the plane touches the whole surface the face lies on; on any other curved face (a\nloft's, a sweep's, a patch's, an extruded spline's) it touches the face itself, with the\nface's exact normal there."
```

Native metadata comparison only; runtime compatibility is not verified.
