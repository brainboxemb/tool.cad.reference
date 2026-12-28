{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "joint.reach — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-joint.reach.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.reach.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"occurrence: id|name; path?: [occurrence ids from the top of the assembly down to occurrence] (which copy of it, when it is inside a sub-assembly placed more than once: each occurrence of a linked subassembly has its own copy of what is inside it); point: [x,y,z] (where its point goes, world); at?: [x,y,z] (its point, in the world where it is now; default: the centre of its bodies' box); z?: [x,y,z] (the way its axis then points); axis?: [x,y,z] (that axis, in the world now; default: its own z); joints?: [ids or names] (only these move toward the point; the other joints of a closed loop they are in follow); scope?: chain|subassembly|joint (default chain: every joint on its chain; subassembly: only those with both ends inside the subassembly that places it; joint: only its own, the nearest one up its chain that moves; with joints, only those given of these); quiet?: bool; continuous?: bool (a frame of a drag: the answer says continuous, and the app's command line doesn't echo it); frame_checks?: int >= 1 (with contact sets on, a frame of a drag: the most positions the step's contact drives sample along the way, all together, once a drive has one clear past its start; the check where each drive starts and closing in on a contact found come on top; it stops at the last one checked clear where they would sample more, stopped_by_budget {budget: frame}). Moves the values of the joints on its chain from where they are to the nearest pose, within their limits, through motion links, keeping closed loops closed as joint.drive does; with contact sets on, they stop where two parts of a set would pass into each other, and the joints of the chain that leave both of those parts where they are go on toward the point (not with z); from?: [{joint, values}] (the values those joints start from instead of the design's, as joint.list gives them: the pose a drag's last frame showed; with contact sets on, refused unless every value is already the design's) → reached; error_mm (and error_deg with z): how close it got; point: where its point is; values: [{joint, name, values}] of the joints that moved, as joint.list gives them; moved; stopped_by_limit: [{joint, value, limit: min|max}]: the limits it rests on short of the point; stopped_by_loop: {joint}: the closed loop that stopped it (its chain alone gets closer); stopped_by_contact: the pair of a contact set that stopped it, as joint.drive says; stopped_by_budget: {budget: samples|work|intersections|frame, fraction}: with contact sets on, a step whose checks need more than one drive may make, or more than frame_checks, goes as far as they allow (reach again to go on); reason: why nothing can move"
```

**0.75.0**

```json
"occurrence: id|name; path?: [occurrence ids from the top of the assembly down to occurrence] (which copy of it, when it is inside a sub-assembly placed more than once: each occurrence of a linked subassembly has its own copy of what is inside it); point: [x,y,z] (where its point goes, world); at?: [x,y,z] (its point, in the world where it is now; default: the centre of its bodies' box); z?: [x,y,z] (the way its axis then points); axis?: [x,y,z] (that axis, in the world now; default: its own z); joints?: [ids or names] (only these move toward the point; the other joints of a closed loop they are in follow); scope?: chain|subassembly|joint (default chain: every joint on its chain; subassembly: only those with both ends inside the subassembly that places it; joint: only its own, the nearest one up its chain that moves; with joints, only those given of these); quiet?: bool; continuous?: bool (a frame of a drag: the answer says continuous, and the app's command line doesn't echo it); frame_checks?: int >= 1 (with contact sets on, a frame of a drag: the most positions the step's contact drives sample along the way, all together, once a drive has one clear past its start; the check where each drive starts and closing in on a contact found come on top; it stops at the last one checked clear where they would sample more, stopped_by_budget {budget: frame}). Moves the values of the joints on its chain from where they are to the nearest pose, within their limits, through motion links, keeping closed loops closed as joint.drive does; with contact sets on, they stop where two parts of a set would pass into each other, and the joints of the chain that leave both of those parts where they are go on toward the point (not with z); from?: [{joint, values}] (the values those joints start from instead of the design's, as joint.list gives them: the pose a drag's last frame showed; with contact sets on, refused unless every value is already the design's) → reached; error_mm (and error_deg with z): how close it got; point: where its point is; values: [{joint, name, values}] of the joints that moved, as joint.list gives them; moved; stopped_by_limit: [{joint, value, limit: min|max}]: the limits it rests on short of the point; stopped_by_loop: {joint}: the closed loop that stopped it (its chain alone gets closer); stopped_by_expression: [{joint, value, expression}]: short of the point, the values expressions set, which it leaves alone (joint.drive moves one and drops its expression); stopped_by_contact: the pair of a contact set that stopped it, as joint.drive says; stopped_by_budget: {budget: samples|work|intersections|frame, fraction}: with contact sets on, a step whose checks need more than one drive may make, or more than frame_checks, goes as far as they allow (reach again to go on); reason: why nothing can move"
```

Native metadata comparison only; runtime compatibility is not verified.
