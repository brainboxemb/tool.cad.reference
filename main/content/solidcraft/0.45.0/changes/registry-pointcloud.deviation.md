{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "pointcloud.deviation — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/registry-pointcloud.deviation.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/pointcloud.deviation.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "compare",
  "id": "pointcloud.deviation",
  "label": "Point Cloud Deviation",
  "panel": "",
  "params": "cloud: id or name; body: body name (not a mesh body); faces?: [face index] (default every face; a face set is always unsigned); tolerance?: mm (0.0001 to 1000, default 0.1); max_samples? (1 to 2000000, default 100000: a larger cloud is sampled at every n-th point); signed?: bool (positive outside the material, negative inside, zero on the boundary; default true for a body that encloses a volume measured on all its faces, refused for any other); worst? (0 to 1000, default 10); per_point?: bool → cloud, body, faces, signed, sign_convention, tolerance_mm, cloud_points, sample_step, sampled, measured, failed, mean_abs_mm, mean_signed_mm, rms_mm, max_abs_mm, within_tolerance, within_tolerance_fraction, outside, inside, on_boundary, worst: [{index, point, closest, distance_mm}], failures: [{index, reason}], distances (with per_point), body_tolerance_mm, point_precision_mm, warnings. Distances are measured on the exact faces, edges and vertices of the body as placed now, from the cloud as placed now; nothing changes. Statistics count each measured point once and are null when no point was measured. The maximum is a sampled maximum, and points far from a part of the body say nothing about that part",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
