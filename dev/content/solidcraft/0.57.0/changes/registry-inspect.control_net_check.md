{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "inspect.control_net_check — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-inspect.control_net_check.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.control_net_check.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "spline_cv",
  "id": "inspect.control_net_check",
  "label": "Check Control Net",
  "panel": "",
  "params": "face: [x,y,z] a point on the face | {\"name\": face name} | {\"index\": k} (needs `body`); body?: name; preset?: print (0.2 mm, the default) | machine (0.05 mm); tolerance_mm?: a typed tolerance instead (0 < t <= 100). -> findings on the control net of the B-spline surface the face lies on, each with a stable id and kind: near_coincident (two points much closer than the net's typical spacing: points, distance_mm, at, join_moves_at_most_mm, within_tolerance), uneven_crease (two neighbouring rows or columns that nearly meet along a run but unevenly: direction, lines, run, gaps, law {trend: steady|rising|falling|turning, start_mm, end_mm, hard: [first, last] | null}, outliers [{index, point, gap_mm, law_gap_mm, off_mm, along_mm, across_mm, along_run}], turns, knot {value, multiplicity}, at) and removable_knots (knots the kernel removes within the tolerance: removed {u,v}, points_before, points_after, count_after, bound_mm, the kernel's certified bound). Also tolerance, net, thresholds {typical_spacing_mm, near_mm, crease_gap_mm}, near_truncated and skipped checks with their reasons. Read-only; points in the world frame",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
