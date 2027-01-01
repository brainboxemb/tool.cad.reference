{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "joint_offset_snaps",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/joint_offset_snaps.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/joint_offset_snaps.json)

Offsets measured from faces \> The joint\_offset\_snaps query

## Native reference text

### The joint_offset_snaps query

`{"query": "joint_offset_snaps", "a": <origin>, "b": <origin>, "field":
"x_offset", "angle": 0, "flip": false, "from": {"a", "b"}, "component":
"Root"}` gives where a drag of one offset of a joint being made or edited
lies flush: `{"snaps": [{"value", "a", "b"}], "shift"}`. Each snap is the
plain offset (mm) at which a planar face of side A's component square to
the offset's axis lies in the plane of a parallel planar face of side B's
component, with the two faces (`a`, `b`: `occurrence` path and
`geometry`), sorted, each value once; `shift` is what the offset's
reference now (`from`, left out for a plain offset) adds to its value, so
that a panel shows a snap at `value − shift`. `field` is `x_offset`,
`y_offset` or `offset`; `angle` (radians) and `flip` as the joint has
them; `component` where the origins' paths start (the active one when left
out). Errors: `field: … is none of x_offset, y_offset and offset`, `angle
must be finite`, an origin's error prefixed with `a:` or `b:`.

```json
{"query": "joint_offset_snaps", "a": {"occurrence": "Box:1", "geometry": "xy"}, "b": {"occurrence": "Plate:1", "geometry": "xy"}, "field": "x_offset", "angle": 0, "flip": true}
→ {"snaps": [{"value": 40, "a": {"occurrence": "Box:1", "geometry": {"body": "F2.b0", "face": …}},
              "b": {"occurrence": "Plate:1", "geometry": {"body": "F1.b0", "face": …}}}],
   "shift": 0}
```

The Joint panel asks it once per state its handles are made in: a drag of
an offset's arrow snaps to these places within 10 px, and released there
the row takes the two faces as its reference at 0 mm (app/COMMANDS.md,
"Joint: face points, offsets from faces and icon rows"). A row measured
from two planar faces at a distance d other than 0 also snaps at each
`value − shift + d`, where that snap's faces lie d apart measured the same
way, and released there takes them at d (from the same answer, no other
query).

Code: `core/model/src/features/joint.rs` (`OffsetFrom`,
`OffsetReference`, `check_direction`), `core/model/src/joints.rs`
(`plain_offset`, `flush_offsets`, `OffsetGeo`, `apply`),
`core/model/src/document/joints.rs` (`Document::offset_snaps`),
`core/model-api/src/joints.rs` (`OffsetFromInput`,
`JointOffsetSnapsQuery`). Tests:
`core/model-tests/joints/src/offsets_from_faces_5789_tests.rs` (a box
joined corner to corner on a plate lands flush; a circle and an edge's
middle aimed along a face; flush faces kept while the plate grows;
Angle 90°; the refusals; the design file, an edit, a design saved before;
Replace Component, Reparent, a linked design's envelope; a design linked
with its components),
`core/model-tests/joints/src/offset_kept_distance_5927_tests.rs` (a linked
design read again), the UI test ui-joint-face-offsets (tools).


## Gap: joints of threaded ends

A `joint_offset_snaps` for `offset` takes the joint's `gap` too, and its
`shift` is then where the threaded ends stand, so a panel shows a snap at
`value − shift` as for an offset measured from faces.
