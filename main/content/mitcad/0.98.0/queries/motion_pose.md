{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "motion_pose",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/motion_pose.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/motion_pose.json)

Interference over a motion

## Upstream example (not replay-verified)

```json
{
  "at": 0.5,
  "motion": {
    "joint": "Hinge",
    "motion": "rz"
  },
  "query": "motion_pose"
}
```

## Native reference text

Interference over a motion

| Query | Fields | Result |
|---|---|---|
| `motion_pose` | `motion` as above, `at` (the joint's value in mm or radians, or the study's step) | `at`, `placements`: `path` (an occurrence, by ids) and `transform` (4×4, row by row) of each occurrence that the motion places elsewhere there than the design does |

## Joints and motion studies checked for collisions

Whether bodies run into each other, or come closer than wanted, while a
joint goes over its range or a motion study over its steps is asked with the
`interference` query's `motion`
([Interference over a
motion](construction-measure.md#interference-over-a-motion)), which also tells a clear motion's least clearance.
`motion_pose` gives where one position of the motion puts the occurrences;
`play_study` and `drive_joint` keep it. The motion is the playback's (motion
links, constraints and flexible occurrences follow), but it goes on through
the contacts of contact sets. `assembly_path` ([Assembly
paths](#assembly-paths)) stays for a body on its way into place.

```json
{"query": "interference", "motion": {"joint": "Hinge", "motion": "rz", "from": 0, "to": "90 deg"}, "clearance": 0.5}
{"query": "motion_pose", "motion": {"study": "Study1"}, "at": 12.5}
```

Code: `core/model/src/document/checked_motion.rs` (`MotionPoser`). Tests:
`core/model-tests/joints/src/interference_motion_7238_tests.rs`.
