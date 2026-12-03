{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "assembly.mass_properties — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/schema-assembly.mass_properties.html"
}

**Changed** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Previous command](../../0.53.0/commands/assembly.mass_properties.md)

[Current command](../commands/assembly.mass_properties.md)

## Output: modified

| Field or JSON Pointer | 0.53.0 | 0.54.1 |
| --- | --- | --- |
| ` /$defs/OccurrenceMass/properties/inertia_omitted_bodies ` | See value pair 1 | See value pair 1 |
| ` /$defs/RigidGroupMass/properties/inertia_omitted_bodies ` | See value pair 2 | See value pair 2 |
| ` /$defs/RigidMass/properties/partial_inertia_local_kg_mm2 ` | See value pair 3 | See value pair 3 |
| ` /$defs/RigidMass/properties/partial_inertia_world_kg_mm2 ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs/OccurrenceMass/properties/inertia_omitted_bodies `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "The closed bodies whose mesh does not close (or whose inertia could not be worked out):\nthey count in `mass`, but their inertia is unknown, which leaves `mass.inertia_*` `null`.\nOmitted when every closed body has one. `mass.partial_inertia_*` then holds the tensor\nof the others.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

#### Value pair 2: ` /$defs/RigidGroupMass/properties/inertia_omitted_bodies `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "The bodies (world names) of its occurrences whose inertia is unknown, as\n`inertia_omitted_bodies` on each occurrence: they leave `mass.inertia_*` `null`, and\n`mass.partial_inertia_*` holds the tensor of the others. Omitted when there are none.",
  "items": {
    "type": "string"
  },
  "type": "array"
}
```

#### Value pair 3: ` /$defs/RigidMass/properties/partial_inertia_local_kg_mm2 `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "`partial_inertia_world_kg_mm2` in the frame's axes, kg·mm². Absent as it is, or when the\nframe is scaled.",
  "items": {
    "items": {
      "format": "double",
      "type": "number"
    },
    "maxItems": 3,
    "minItems": 3,
    "type": "array"
  },
  "maxItems": 3,
  "minItems": 3,
  "type": [
    "array",
    "null"
  ]
}
```

#### Value pair 4: ` /$defs/RigidMass/properties/partial_inertia_world_kg_mm2 `

**0.53.0**

Not present.

**0.54.1**

```json
{
  "description": "Present only when `inertia_world_kg_mm2` is `null` because some closed bodies' meshes do\nnot close (`inertia_omitted_bodies` on the occurrence or group names them): the tensor of\nthe bodies whose inertia is known, in the same world axes, about the same point as the\nfull tensor would be (this record's `center_of_mass_mm`, the centre of ALL the closed\nbodies, the omitted ones' mass included) and in the same units. It is not the tensor\nabout the centre of mass of the known bodies alone, so that the full tensor is this one\nplus the omitted bodies' own terms about the same point. It is a lower bound of the\ntruth, never the inertia: `inertia_world_kg_mm2` stays `null`.",
  "items": {
    "items": {
      "format": "double",
      "type": "number"
    },
    "maxItems": 3,
    "minItems": 3,
    "type": "array"
  },
  "maxItems": 3,
  "minItems": 3,
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
