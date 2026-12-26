{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "joint.list — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-joint.list.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/joint.list.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"quiet?, filters (a joint is kept when it passes every one given): kinds?: [types], exclude_rigid?, exclude_rigid_groups? (the rigid joints holding a component's contents together, as an imported assembly's placements), moving_only? (no rigid or suppressed joints), occurrences?: [id|name] (an end at one of them or inside one; dof narrowed to them too); dof_free_only? (dof lists only occurrences that can still move); summary? → joints (type, occurrences, values, limits, offset_xy: [x,y] in mm, offset_axis_world: [x,y,z] (the world direction a positive offset is measured along); expressions: {offset_x?, offset_y?, offset?, angle?, values?} when they were typed as expressions), origins, links, degrees of freedom, conflicts, floating: [{occurrences, joints}] (joint chains joined to nothing grounded: the solver holds one of each where the design has it, so driving them moves nothing), omitted?: {joints, by_type, floating, dof} (what the filters left out), summary?: {joints, by_type, suppressed, rigid_groups: [{component, name, joints, members}] (the 20 largest), more_rigid_groups?: {groups, joints}}"
```

**0.73.0**

```json
"quiet?, filters (a joint is kept when it passes every one given): kinds?: [types], exclude_rigid?, exclude_rigid_groups? (the rigid joints holding a component's contents together, as an imported assembly's placements), moving_only? (no rigid, suppressed or inactive joints), occurrences?: [id|name] (an end at one of them or inside one; dof narrowed to them too); dof_free_only? (dof lists only occurrences that can still move); summary? → joints (type, occurrences, values, limits, offset_xy: [x,y] in mm, angle: the fixed turn in deg that `values` start from, offset_axis_world: [x,y,z] (the world direction a positive offset is measured along); inactive?: true (it places nothing now, though suppressed is false: a part it joins is not placed, as when the active configuration suppresses it); expressions: {offset_x?, offset_y?, offset?, angle?, values?} when they were typed as expressions), origins, links, degrees of freedom, conflicts, floating: [{occurrences, joints}] (joint chains joined to nothing grounded: the solver holds one of each where the design has it, so driving them moves nothing), omitted?: {joints, by_type, floating, dof} (what the filters left out), summary?: {joints, by_type, suppressed, rigid_groups: [{component, name, joints, members}] (the 20 largest), more_rigid_groups?: {groups, joints}}"
```

Native metadata comparison only; runtime compatibility is not verified.
