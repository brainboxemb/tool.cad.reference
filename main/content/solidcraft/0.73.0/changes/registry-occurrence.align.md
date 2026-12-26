{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "occurrence.align — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-occurrence.align.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/occurrence.align.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Position", "in_menu": false, "label": "Align", "tab": "Assemble Mode"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"occurrence?, occurrences?, path?, paths?: placements to move together; from | from_face | from_plane; to | to_face | to_plane; flip?: bool; capture?: bool (default true); move_grounded?: bool (default false). Moves only the chosen occurrence placements in world coordinates without changing shared component geometry; a placement inside a component placed more than once moves in every placement of it, and the reply's `shared` lists those paths"
```

**0.73.0**

```json
"occurrence?, occurrences?, path?, paths?: placements to move together; from | from_face | from_plane; to | to_face | to_plane; or from_frame and to_frame (joint origins) with match_axes: [tx, ty, tz, rx, ry, rz] (six booleans for movement and rotation in source axes), angle?: extra turn in degrees; flip?: bool; coaxial?: bool (two circle_center sides: onto the target's axis, keeping the place along it); capture?: bool (default true); move_grounded?: bool (default false). Moves only the chosen occurrence placements in world coordinates without changing shared component geometry; a placement inside a component placed more than once moves in every placement of it, and the reply's `shared` lists those paths; when joints hold a placement to something fixed and put it back, the reply adds reverted: true and a warning naming the joint"
```

Native metadata comparison only; runtime compatibility is not verified.
