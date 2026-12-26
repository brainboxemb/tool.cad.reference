{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "scan.align — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-scan.align.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/scan.align.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Arrange", "in_menu": true, "label": "Align Scan", "tab": "Model"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"cloud?: point cloud id or name | occurrence?/occurrences?/path?/paths?: mesh occurrence(s) to align (give cloud or occurrences, not both); plane: {points: [[x,y,z], ...]} (>= 3 noncollinear samples) | XY|XZ|YZ | construction plane name | {origin, normal} | {face: [x,y,z]}; direction: {from: [x,y,z], to: [x,y,z]} | {vector: [x,y,z]} | X|Y|Z|-X|-Y|-Z | construction axis name or id (projected into primary plane); origin: [x,y,z] | \"origin\" (projected onto primary plane); target?: \"world\" (default) | XY|XZ|YZ | construction plane name | {origin, x_axis, z_axis}; flip_normal?: bool; flip_direction?: bool; tolerance?: mm (default 1e-6); preview?: bool (compute fit residuals and transform without modifying the document); capture?: bool (occurrences, default true); move_grounded?: bool (occurrences, default false) → preview, target_kind, moved_names, plane (rms_residual_mm, max_abs_residual_mm, is_planar), origin (raw_origin, projected_origin, off_plane_distance_mm), source_frame, target_frame, world_transform, world_matrix, determinant, orthogonality_error"
```

**0.73.0**

```json
"cloud?: point cloud id or name | occurrence?/occurrences?/path?/paths?: mesh occurrence(s) to align (give cloud or occurrences, not both); plane: {points: [[x,y,z], ...]} (>= 3 noncollinear samples) | XY|XZ|YZ | construction plane name | {origin, normal} | {face: [x,y,z]}; direction: {from: [x,y,z], to: [x,y,z]} | {vector: [x,y,z]} | X|Y|Z|-X|-Y|-Z | construction axis name or id (projected into primary plane); origin: [x,y,z] | \"origin\" | {points: [[x,y,z], ...]} (the average of the points; points spread evenly round a hole or ring give its middle) (projected onto primary plane); target?: \"world\" (default) | XY|XZ|YZ | construction plane name | {origin, x_axis, z_axis}; flip_normal?: bool; flip_direction?: bool; tolerance?: mm (default 1e-6); preview?: bool (compute fit residuals and transform without modifying the document); capture?: bool (occurrences, default true); move_grounded?: bool (occurrences, default false) → preview, target_kind, moved_names, plane (rms_residual_mm, max_abs_residual_mm, is_planar), origin (raw_origin, projected_origin, off_plane_distance_mm), source_frame, target_frame, world_transform, world_matrix, determinant, orthogonality_error"
```

Native metadata comparison only; runtime compatibility is not verified.
