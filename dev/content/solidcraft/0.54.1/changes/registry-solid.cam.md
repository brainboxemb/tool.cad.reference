{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "solid.cam — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-solid.cam.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/solid.cam.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "gear",
  "id": "solid.cam",
  "label": "Lift Cam",
  "panel": "",
  "params": "base_radius (mm, > 0), roller_radius? (mm, >= 0, default 0), stages ([{law: dwell|linear|harmonic|cycloidal, sweep_deg, end_lift, start_lift?}]: sweeps summing to 360 deg), thickness? (mm: extrude solid body when given), bore_diameter? (mm: coaxial through-bore, requires thickness), plane? (XY|XZ|YZ, default XY), offset? (mm, default 0), fit_tolerance? (mm, 0.0001..10, default 0.01), samples_per_stage? (8..360, default 36), name? -> sketch, body?, volume_mm3?, area_mm2?, max_lift, min_lift, max_lever_radius, max_pressure_angle_deg, min_curvature_radius, c0_continuous, c1_continuous, stages",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
