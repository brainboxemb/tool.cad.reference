{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "construct.plane.offset — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-construct.plane.offset.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/construct.plane.offset.md)

[Current command](../commands/construct.plane.offset.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | ` "base: XY\|XZ\|YZ\|plane name, or a planar face {face: [x,y,z], body?, index?, path?}; offset: expr, or through: a point ref (vertex, sketch point, construction point) the plane goes through, parallel to base; name?" ` | ` "base: XY\|XZ\|YZ\|construction plane name or id, or a planar face {face: [x,y,z], body?, index?, path?}; offset: expr, or through: a point ref (vertex, sketch point, construction point) the plane goes through, parallel to base; name?" ` |

Native metadata comparison only; runtime compatibility is not verified.
