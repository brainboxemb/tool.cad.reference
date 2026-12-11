{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "assembly.mass_properties — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-assembly.mass_properties.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/assembly.mass_properties.md)

## Output: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/OccurrenceMass/properties/inertia_omitted_bodies/description ` | See value pair 1 | See value pair 1 |
| ` /$defs/RigidMass/properties/inertia_world_kg_mm2/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/OccurrenceMass/properties/inertia_omitted_bodies/description `

**0.57.0**

```json
"The closed bodies whose mesh does not close (or whose inertia could not be worked out):\nthey count in `mass`, but their inertia is unknown, which leaves `mass.inertia_*` `null`.\nOmitted when every closed body has one. `mass.partial_inertia_*` then holds the tensor\nof the others."
```

**0.61.0**

```json
"The closed bodies whose inertia is unknown (a mesh body whose mesh does not close, or a\nfailed exact integration):\nthey count in `mass`, but their inertia is unknown, which leaves `mass.inertia_*` `null`.\nOmitted when every closed body has one. `mass.partial_inertia_*` then holds the tensor\nof the others."
```

#### Value pair 2: ` /$defs/RigidMass/properties/inertia_world_kg_mm2/description `

**0.57.0**

```json
"Inertia tensor about the centre of mass, world axes, kg·mm², row by row: the moments on\nthe diagonal (Ixx = ∫ (y² + z²) dm …), the negated products of inertia off it\n(−∫ x y dm …), as URDF and most dynamics libraries take it. `null` when a closed body's\nmesh does not close (a warning names it)."
```

**0.61.0**

```json
"Inertia tensor about the centre of mass, world axes, kg·mm², row by row: the moments on\nthe diagonal (Ixx = ∫ (y² + z²) dm …), the negated products of inertia off it\n(−∫ x y dm …), as URDF and most dynamics libraries take it. `null` when a closed body's\ninertia is unknown: a mesh body whose mesh does not close, or a failed exact integration\n(a warning names it)."
```

Native metadata comparison only; runtime compatibility is not verified.
