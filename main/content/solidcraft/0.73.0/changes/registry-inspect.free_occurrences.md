{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.free_occurrences — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-inspect.free_occurrences.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.free_occurrences.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"occurrences?: [id|name] (only these top-level occurrences; default: every one) → occurrences: [{occurrence, name, dof, joints (not suppressed, to other occurrences), nearest_neighbor: {occurrence (0: a body of the design itself), name, distance_mm, touching} | null, is_fastener (a standard part of parts.library other than a bearing), unseated_fastener (a fastener with no joint to a part it touches or to its nearest neighbour, or with no joint at all and no neighbour)}] (top-level occurrences that are not grounded and have dof > 0, which includes those with no joint; a group nothing fixed reaches holds one of its own parts (dof 0), which is then not listed, as in joint.list); summary: {free, unseated_fasteners}; unchecked_count (mesh bodies, which are not measured, plus pairs the distance check could not measure; 0 when nothing is free; non-zero means a neighbour may be missing). Degrees of freedom are those of joint.list; neighbours are the nearest bodies of inspect.clearance, measured on the exact faces and edges (reads only: nothing changes)"
```

**0.73.0**

```json
"occurrences?: [id|name] (only these top-level occurrences; default: every one) → occurrences: [{occurrence, name, dof, joints (not suppressed, to other occurrences), nearest_neighbor: {occurrence (0: a body of the design itself), name, distance_mm, touching} | null, is_fastener (a standard part of parts.library other than a bearing), unseated_fastener (a fastener with no joint to a part it touches or to its nearest neighbour, or with no joint at all and no neighbour)}] (top-level occurrences that are not grounded and have dof > 0, which includes those with no joint; a group nothing fixed reaches holds one of its own parts (dof 0), which is then not listed, as in joint.list); summary: {free, unseated_fasteners}; unchecked_count (mesh bodies, which are not measured, plus pairs the distance check could not measure; 0 when nothing is free; non-zero means a neighbour may be missing); driven (only when there are some): [{occurrence, name, follows, follows_name, by: mirror|pattern}], the occurrences the joints leave free but another places (a mirror image that follows its source, a component-pattern copy), not listed in occurrences nor counted as free. Degrees of freedom are those of joint.list; neighbours are the nearest bodies of inspect.clearance, measured on the exact faces and edges (reads only: nothing changes)"
```

Native metadata comparison only; runtime compatibility is not verified.
