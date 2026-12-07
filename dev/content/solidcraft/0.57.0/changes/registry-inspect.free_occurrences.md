{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "inspect.free_occurrences — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-inspect.free_occurrences.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/inspect.free_occurrences.md)

[Current command](../commands/inspect.free_occurrences.md)

## Registry fields

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` state ` | **Not present** | ` {"checked": null, "pressed": false} ` |

#### Value pair 1: ` params `

**0.56.0**

```json
"occurrences?: [id|name] (only these top-level occurrences; default: every one) → occurrences: [{occurrence, name, dof, joints (not suppressed, to other occurrences), nearest_neighbor: {occurrence (0: a body of the design itself), name, distance_mm, touching} | null, is_fastener (a standard part of parts.library other than a bearing), unseated_fastener (a fastener with no joint to a part it touches or to its nearest neighbour, or with no joint at all and no neighbour)}] (top-level occurrences that are not grounded and have dof > 0, which includes those with no joint; with nothing grounded the solver fixes the first joint's A side (dof 0), which is then not listed, as in joint.list); summary: {free, unseated_fasteners}; unchecked_count (mesh bodies, which are not measured, plus pairs the distance check could not measure; 0 when nothing is free; non-zero means a neighbour may be missing). Degrees of freedom are those of joint.list; neighbours are the nearest bodies of inspect.clearance, measured on the exact faces and edges (reads only: nothing changes)"
```

**0.57.0**

```json
"occurrences?: [id|name] (only these top-level occurrences; default: every one) → occurrences: [{occurrence, name, dof, joints (not suppressed, to other occurrences), nearest_neighbor: {occurrence (0: a body of the design itself), name, distance_mm, touching} | null, is_fastener (a standard part of parts.library other than a bearing), unseated_fastener (a fastener with no joint to a part it touches or to its nearest neighbour, or with no joint at all and no neighbour)}] (top-level occurrences that are not grounded and have dof > 0, which includes those with no joint; a group nothing fixed reaches holds one of its own parts (dof 0), which is then not listed, as in joint.list); summary: {free, unseated_fasteners}; unchecked_count (mesh bodies, which are not measured, plus pairs the distance check could not measure; 0 when nothing is free; non-zero means a neighbour may be missing). Degrees of freedom are those of joint.list; neighbours are the nearest bodies of inspect.clearance, measured on the exact faces and edges (reads only: nothing changes)"
```

Native metadata comparison only; runtime compatibility is not verified.
