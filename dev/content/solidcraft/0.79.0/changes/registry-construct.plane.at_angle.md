{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "construct.plane.at_angle — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-construct.plane.at_angle.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/construct.plane.at_angle.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"base?: XY|XZ|YZ|construction plane name or id, or a planar face {face: [x,y,z], body?, index?, path?}. Without base the plane goes through the axis. At 0 degrees: XY brought onto an origin, construction or {origin, dir} axis (XZ when the sine of the angle to vertical is at most 1e-6); an adjacent flat face along a straight edge; perpendicular to the sketch for a 2D sketch line. Other picks need base; axis: X|Y|Z|construction axis name (followed: the plane moves with the axis)|{origin, dir} (origin: [x,y,z] of numbers or length expressions, followed as the parameters change) | {edge|face: [x,y,z]} (a straight or circular edge, or a cylinder, cone or torus face: about its axis, followed as the model changes) | {sketch, curve} (a line of a sketch, followed as the sketch changes); angle: expr; direction_only?: bool (default false: turn about the axis as a line; true: project the axis direction onto base and turn about the line through pivot, or the base origin); pivot?: point ref (only with direction_only; vertex, sketch point, construction point); through_axis?: bool (with a base, default false: the base turns about the axis where it is; true: the base is first brought onto the axis, so the plane goes through it even when it is off the base; not with direction_only); reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name?"
```

**0.79.0**

```json
"attachment?: as sketch.create (applied after reverse); base?: XY|XZ|YZ|construction plane name or id, or a planar face {face: [x,y,z], body?, index?, path?}. Without base the plane goes through the axis. At 0 degrees: XY brought onto an origin, construction or {origin, dir} axis (XZ when the sine of the angle to vertical is at most 1e-6); an adjacent flat face along a straight edge; perpendicular to the sketch for a 2D sketch line. Other picks need base; axis: X|Y|Z|construction axis name (followed: the plane moves with the axis)|{origin, dir} (origin: [x,y,z] of numbers or length expressions, followed as the parameters change) | {edge|face: [x,y,z]} (a straight or circular edge, or a cylinder, cone or torus face: about its axis, followed as the model changes) | {sketch, curve} (a line of a sketch, followed as the sketch changes); angle: expr; direction_only?: bool (default false: turn about the axis as a line; true: project the axis direction onto base and turn about the line through pivot, or the base origin); pivot?: point ref (only with direction_only; vertex, sketch point, construction point); through_axis?: bool (with a base, default false: the base turns about the axis where it is; true: the base is first brought onto the axis, so the plane goes through it even when it is off the base; not with direction_only); reverse?: bool (Reverse normal: the plane faces the other way, in the same place; default false); name?"
```

Native metadata comparison only; runtime compatibility is not verified.
