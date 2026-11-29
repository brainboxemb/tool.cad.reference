{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "motion.simulate — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-motion.simulate.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/motion.simulate.md)

## Native metadata

```json
{
  "disabled_reason": "needs a component that is not grounded",
  "enabled": false,
  "icon": "play",
  "id": "motion.simulate",
  "label": "Simulate Motion",
  "panel": "",
  "params": "duration: s (> 0, at most 3600); step?: s (default 0.001); output_interval?: s (default duration/100, at least the step); gravity?: [x,y,z] mm/s² (default [0,0,-9806.65]) → groups: [{group, occurrences, mass_kg}] (the moving rigid groups, as assembly.mass_properties finds them), joints: [ids] and links: [indices] simulated, samples: [{time, groups: [{group, origin, x, y, z}] (each moving group's frame, world mm), joints: [{joint, values}] (deg and mm), energy: {kinetic, potential} (J)}], steps, max_constraint_error (the maximum absolute equation residual at output samples, in mm for translations, radians for angular links and dimensionless for axis alignment), redundant_equations, warnings. Starts where the assembly is, at rest, every body at its material's density; revolute, slider, cylindrical, planar, ball and rigid joints between rigid groups, and gear, rack-and-pinion and screw links; a joint inside one rigid group or between fixed groups is left out. Read-only: the design does not move",
  "shortcut": null,
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
