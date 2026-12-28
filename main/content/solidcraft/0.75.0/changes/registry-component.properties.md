{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "component.properties — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-component.properties.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.properties.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"component?: id or name (default active); descendants?: bool (default true); about?: [x, y, z] (mm). Measures the first placement, or all placements for root, including pending moves; material-aware mass and center of mass in world coordinates; volume, density, mass, center of mass and inertia_g_mm2 (the inertia tensor about the body's center of mass, world axes, integrated on its exact surfaces; a mesh body's from its triangles) only for closed, consistently oriented bodies; total.open_bodies_skipped counts open bodies excluded from volume/mass totals; a body the kernel cannot measure (degenerate or zero volume) is left out and named in unmeasured_bodies and warnings; when a closed body's inertia is unknown (a mesh body whose mesh does not close, or a failed exact integration, named in warnings), total.inertia_g_mm2 stays null and total.partial_inertia_g_mm2 (the other bodies, about the same centre) and total.inertia_omitted_bodies appear; total.first_moment_g_mm (mass × center of mass), inertia_g_mm2 about the total center of mass, principal_moments_g_mm2 (smallest first) and principal_axes (unit, right-handed); with about, total.inertia_about {point, inertia_g_mm2}. A placement inside it that counts as a reference (its occurrence's bom_type, else its component's) adds nothing, nor does anything inside that; the placement measured counts whatever its type"
```

**0.75.0**

```json
"component?: id or name (default active); descendants?: bool (default true); about?: [x, y, z] | {point} | {axis} (what to give the moment of inertia about too: a point in mm; point: {vertex: [x, y, z]} or a construction point's name; axis: {edge: [x, y, z]} (straight or circular), {face: [x, y, z]} (cylinder, cone or torus), X, Y, Z, a construction axis's name, {sketch, curve} (a sketch line) or {origin?, dir}. A pick is a point on it in world mm, and body beside it, the body's name as the view shows it such as `Block (Block:2)`, says which placement of a part is meant; one that finds nothing, or an edge with no axis, is refused with the reason); measures the first placement, or all placements for root, including pending moves; material-aware mass and center of mass in world coordinates; volume, density, mass, center of mass and inertia_g_mm2 (the inertia tensor about the body's center of mass, world axes, integrated on its exact surfaces; a mesh body's from its triangles) only for closed, consistently oriented bodies; total.open_bodies_skipped counts open bodies excluded from volume/mass totals; a body the kernel cannot measure (degenerate or zero volume) is left out and named in unmeasured_bodies and warnings; when a closed body's inertia is unknown (a mesh body whose mesh does not close, or a failed exact integration, named in warnings), total.inertia_g_mm2 stays null and total.partial_inertia_g_mm2 (the other bodies, about the same centre) and total.inertia_omitted_bodies appear; total.first_moment_g_mm (mass × center of mass), inertia_g_mm2 about the total center of mass, principal_moments_g_mm2 (smallest first) and principal_axes (unit, right-handed); with about, total.inertia_about: {point, inertia_g_mm2} (the tensor about the point, world axes) or {axis: {origin, direction}, moment_g_mm2, radius_of_gyration_mm} (one moment about the line, the same either way along it); while total.inertia_g_mm2 is null, its inertia_g_mm2, or its moment_g_mm2 and radius_of_gyration_mm, are null too. A placement inside it that counts as a reference (its occurrence's bom_type, else its component's) adds nothing, nor does anything inside that; the placement measured counts whatever its type"
```

Native metadata comparison only; runtime compatibility is not verified.
