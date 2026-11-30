{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "scan.align — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-scan.align.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/scan.align.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "align",
  "id": "scan.align",
  "label": "Align Scan",
  "panel": "MODIFY",
  "params": "cloud?: point cloud id or name | occurrence?/occurrences?/path?/paths?: mesh occurrence(s) to align (give cloud or occurrences, not both); plane: {points: [[x,y,z], ...]} (>= 3 noncollinear samples) | XY|XZ|YZ | construction plane name | {origin, normal} | {face: [x,y,z]}; direction: {from: [x,y,z], to: [x,y,z]} | {vector: [x,y,z]} | X|Y|Z|-X|-Y|-Z | construction axis name (projected into primary plane); origin: [x,y,z] | \"origin\" (projected onto primary plane); target?: \"world\" (default) | XY|XZ|YZ | construction plane name | {origin, x_axis, z_axis}; flip_normal?: bool; flip_direction?: bool; tolerance?: mm (default 1e-6); preview?: bool (compute fit residuals and transform without modifying the document); capture?: bool (occurrences, default true); move_grounded?: bool (occurrences, default false) → preview, target_kind, moved_names, plane (rms_residual_mm, max_abs_residual_mm, is_planar), origin (raw_origin, projected_origin, off_plane_distance_mm), source_frame, target_frame, world_transform, world_matrix, determinant, orthogonality_error",
  "shortcut": null,
  "tab": "SOLID"
}
```

Native metadata comparison only; runtime compatibility is not verified.
