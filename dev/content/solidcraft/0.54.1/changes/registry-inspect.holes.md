{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "inspect.holes — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-inspect.holes.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/inspect.holes.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "inspect.holes",
  "label": "Inspect Holes",
  "panel": "",
  "params": "body?: name (default every solid body); angle_tolerance_deg?: degrees (default 0.001: a hole whose axis leans more than this from its face's normal is off_normal) → holes: [{body, center (the entry point), axis (unit, into the material), diameter, depth (from the entry, counterbore and countersink included, a drill point's cone not), through, thread?: {designation, hand, class?, modeled} (from the hole feature), counterbore?: {diameter, depth}, countersink?: {diameter, angle_deg}, source_feature?: {id, name} (the feature the hole's wall traces to), normal_deviation_deg? (axis against the inward normal of the planar face it starts on), off_normal}]; groups: [{diameter, depth, through, thread?, counterbore?, countersink?, quantity, holes: [indices into holes]}] (identical specifications, for a hole table); angle_tolerance_deg; unchecked: [{body, reason}] (mesh bodies). Read from the exact faces of the final bodies (after mirrors, patterns and moves), whatever made the holes; nothing is changed",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
