{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "assembly.mass_properties — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-assembly.mass_properties.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/assembly.mass_properties.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"every_placement?: bool (default false: an occurrence inside a subassembly placed more than once is listed at the subassembly's first placement only, with a warning; true: at each of its placements, by its path, in the groups as at the first; refused for a design of 100000 placements or more) → occurrences: [{occurrence (0: the design's own bodies), name, component, path, group, fixed, frame {origin, x, y, z}, bodies: [{name, material, density_g_cm3, closed, volume_mm3, mass_kg}], open_bodies_skipped, mass}], groups: [{group, occurrences, fixed, frame_occurrence, frame, mass}] (occurrences an unsuppressed rigid joint ties together, and a nested occurrence no joint places with its parent; fixed: holds the design or a grounded occurrence), warnings. mass: {mass_kg, center_of_mass_mm (world), center_of_mass_local_mm, inertia_world_kg_mm2, inertia_local_kg_mm2 (about the centre of mass, in world and frame axes; null when a closed body's mesh does not close, then partial_inertia_world_kg_mm2 and partial_inertia_local_kg_mm2 hold the tensor of the other bodies about the same centre, and the occurrence or group lists inertia_omitted_bodies)} or null when massless. Read-only; pending moves count; each body at its material's density (the default material's when none is assigned)"
```

**0.61.0**

```json
"every_placement?: bool (default false: an occurrence inside a subassembly placed more than once is listed at the subassembly's first placement only, with a warning; true: at each of its placements, by its path, in the groups as at the first; refused for a design of 100000 placements or more) → occurrences: [{occurrence (0: the design's own bodies), name, component, path, group, fixed, frame {origin, x, y, z}, bodies: [{name, material, density_g_cm3, closed, volume_mm3, mass_kg}], open_bodies_skipped, mass}], groups: [{group, occurrences, fixed, frame_occurrence, frame, mass}] (occurrences an unsuppressed rigid joint ties together, and a nested occurrence no joint places with its parent; fixed: holds the design or a grounded occurrence), warnings. mass: {mass_kg, center_of_mass_mm (world), center_of_mass_local_mm, inertia_world_kg_mm2, inertia_local_kg_mm2 (about the centre of mass, in world and frame axes; integrated on the exact surfaces, a mesh body's summed over its triangles; null when a closed body's inertia is unknown (a mesh body whose mesh does not close, or a failed exact integration, named in warnings), then partial_inertia_world_kg_mm2 and partial_inertia_local_kg_mm2 hold the tensor of the other bodies about the same centre, and the occurrence or group lists inertia_omitted_bodies)} or null when massless. Read-only; pending moves count; each body at its material's density (the default material's when none is assigned)"
```

Native metadata comparison only; runtime compatibility is not verified.
