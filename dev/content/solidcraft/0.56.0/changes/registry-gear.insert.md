{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "gear.insert — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-gear.insert.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/gear.insert.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "gear",
  "id": "gear.insert",
  "label": "Insert Gear",
  "panel": "INSERT",
  "params": "module (mm), teeth (6..1000), pressure_angle? (deg, default 20), face_width? (mm), profile_shift?, backlash? (mm), flank_points? (2..64, default 8: the profile accuracy), clearance? (0..0.6 of the module, default 0.25: how far the roots lie below the dedendum line), backlash_direction? (thinner, the default: the backlash comes off the teeth; thicker: it is added, for a mate that carries the clearance), internal? (bool: a ring with its teeth inward; no profile shift), rim_thickness? (mm, internal only, default 2 × module), bore_diameter? (mm, external only: an axle hole), bore_offset? (mm: the hole's centre along +X), helix_angle? (deg, -45..45, default 0: teeth twisted over the face width, positive right-hand), double_helical? (bool, external only: two mirrored halves), name? → component, occurrence, name, pitch/base/tip/root diameters",
  "shortcut": null,
  "tab": "SOLID"
}
```

Native metadata comparison only; runtime compatibility is not verified.
