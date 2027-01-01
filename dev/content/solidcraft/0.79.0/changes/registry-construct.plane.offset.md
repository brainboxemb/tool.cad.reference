{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "construct.plane.offset — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-construct.plane.offset.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.plane.offset.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"base: XY|XZ|YZ|construction plane name or id, a planar face {face: [x,y,z], body?, index?, path?} (the plane's origin at the face's middle), or a sketch {sketch: id or name} (its plane, the origin at the middle of its geometry); offset: expr, or through: a point ref (vertex, sketch point, construction point) the plane goes through, parallel to base; centred?: bool (a face base: false keeps the origin where the world origin falls on the face, as older Offset Planes have it); reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name?"
```

**0.79.0**

```json
"attachment?: as sketch.create (applied after reverse); base: XY|XZ|YZ|construction plane name or id, a planar face {face: [x,y,z], body?, index?, path?} (the plane's origin at the face's middle), or a sketch {sketch: id or name} (its plane, the origin at the middle of its geometry); offset: expr, or through: a point ref (vertex, sketch point, construction point) the plane goes through, parallel to base; centred?: bool (a face base: false keeps the origin where the world origin falls on the face, as older Offset Planes have it); reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name?"
```

Native metadata comparison only; runtime compatibility is not verified.
