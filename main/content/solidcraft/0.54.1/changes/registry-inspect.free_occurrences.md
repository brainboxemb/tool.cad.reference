{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "inspect.free_occurrences — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-inspect.free_occurrences.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/inspect.free_occurrences.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "interference",
  "id": "inspect.free_occurrences",
  "label": "Free Occurrences",
  "panel": "",
  "params": "occurrences?: [id|name] (only these top-level occurrences; default: every one) → occurrences: [{occurrence, name, dof, joints (not suppressed, to other occurrences), nearest_neighbor: {occurrence (0: a body of the design itself), name, distance_mm, touching} | null, is_fastener (a standard part of parts.library other than a bearing), unseated_fastener (a fastener with no joint to a part it touches or to its nearest neighbour, or with no joint at all and no neighbour)}] (top-level occurrences that are not grounded and have dof > 0, which includes those with no joint; with nothing grounded the solver fixes the first joint's A side (dof 0), which is then not listed, as in joint.list); summary: {free, unseated_fasteners}; unchecked_count (mesh bodies, which are not measured, plus pairs the distance check could not measure; 0 when nothing is free; non-zero means a neighbour may be missing). Degrees of freedom are those of joint.list; neighbours are the nearest bodies of inspect.clearance, measured on the exact faces and edges (reads only: nothing changes)",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
