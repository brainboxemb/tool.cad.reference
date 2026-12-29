{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "pointcloud.deviation — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/registry-pointcloud.deviation.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/pointcloud.deviation.md)

## Registry fields

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.75.0**

```json
"cloud: id or name OR mesh: placed mesh body name (give exactly one); body: CAD body name; faces?: [face index] (default every face; a face set is always unsigned); tolerance?: mm (0.0001 to 1000, default 0.1); max_samples? (1 to 2000000, default 100000: a larger scan is sampled at every n-th point); signed?: bool (positive outside the material, negative inside, zero on the boundary; default true for a body that encloses a volume measured on all its faces, refused for any other); worst? (0 to 1000, default 10); per_point?: bool → cloud and cloud_points or mesh and mesh_vertices, body, faces, signed, sign_convention, tolerance_mm, sample_step, sampled, measured, failed, mean_abs_mm, mean_signed_mm, rms_mm, max_abs_mm, within_tolerance, within_tolerance_fraction, outside, inside, on_boundary, worst: [{index, point, closest, distance_mm}], failures: [{index, reason}], distances (with per_point), body_tolerance_mm, point_precision_mm (cloud only), warnings. Each sample measures one cloud point or shared mesh vertex in index order against the exact faces, edges and vertices of the body. Both inputs keep their current placements. Statistics count each measured point once and are null when no point was measured. The sampled maximum says nothing about unscanned areas"
```

**0.76.0**

```json
"cloud: id or name OR mesh: placed mesh body name (give exactly one); body: CAD body name; shown_only?: bool (cloud only, default false); faces?: [face index] (default every face; a face set is always unsigned); tolerance?: mm (0.0001 to 1000, default 0.1); max_samples? (1 to 2000000, default 100000: a larger scan is sampled at every n-th point); signed?: bool (positive outside the material, negative inside, zero on the boundary; default true for a body that encloses a volume measured on all its faces, refused for any other); worst? (0 to 1000, default 10); per_point?: bool → cloud and cloud_points or mesh and mesh_vertices, body, faces, signed, sign_convention, tolerance_mm, sample_step, sampled, measured, failed, left_out?, left_out_by?, sample_indices?, mean_abs_mm, mean_signed_mm, rms_mm, max_abs_mm, within_tolerance, within_tolerance_fraction, outside, inside, on_boundary, worst: [{index, point, closest, distance_mm}], failures: [{index, reason}], distances (with per_point), body_tolerance_mm, point_precision_mm (cloud only), warnings. Each sample measures one cloud point or shared mesh vertex in index order against the exact faces, edges and vertices of the body. Both inputs keep their current placements. Statistics count each measured point once and are null when no point was measured. The sampled maximum says nothing about unscanned areas"
```

Native metadata comparison only; runtime compatibility is not verified.
