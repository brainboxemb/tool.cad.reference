{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "align",
  "type": "reference",
  "url": "/mitcad/0.100.0/features/align.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.100.0/features/align.json)

Feature definitions \> align

## Native reference text

### align

An align moves bodies rigidly so that a point, an axis or a plane of
theirs lands on another; it keeps the geometry, so the alignment follows
edits.

```json
{"type": "align", "bodies": ["F2.b0"],
 "from": {"type": "plane", "plane": {"body": "F2.b0", "face": "F2:start(…)"}},
 "to": {"type": "plane", "plane": "xy"}, "flip": false, "angle": 0}
```

- `bodies`: the bodies to move.
- `from`, `to`: each `{"type": "point", "point": …}`, `{"type": "axis",
  "axis": …}` or `{"type": "plane", "plane": …}`:
  - a point goes onto a point, onto the nearest point of a line, or onto
    a plane along the plane's normal only, so that it does not move
    sideways;
  - an axis goes onto an axis: the direction turns onto the target
    direction and the axis's point onto the target line (circle centres
    meet);
  - a plane goes onto a plane with the normals opposite (faces against
    each other) and the origins together (a face's origin is its middle,
    its axes the face's usual ones).
- `flip` (default false): turns the moved geometry over (directions and
  normals the same way).
- `angle` (radians, optional): turns the bodies about the target axis or
  normal.

An align moves the whole way; to move along one axis only, use a `move`
by `point_to_point` with `along` ([Point to Point along one
axis](#point-to-point-along-one-axis)). Like a move without copy, an
align places the bodies as a location on their own shapes and turns their
own directions with them ([Directions of a moved
body](#directions-of-a-moved-body)).
