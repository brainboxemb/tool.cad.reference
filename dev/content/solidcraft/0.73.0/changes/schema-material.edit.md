{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "material.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-material.edit.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/material.edit.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/opacity/description ` | `` "The new look's opacity: needs `appearance` or `color`." `` | `` "The new look's opacity. Without `appearance` or `color` it changes the material's current\nlook: a material without one needs `color`, and a PBR look needs `pbr: null` too." `` |
| ` /properties/pbr/description ` | `` "The look's opaque PBR response; it needs `appearance` or `color`, and an opaque look. `null` selects scalar shading. Left out, a library appearance keeps its own response." `` | `` "The look's opaque PBR response; it needs `appearance` or `color` (in an edit, or a material that has a look), and an opaque look. `null` selects scalar shading. Left out, a library appearance keeps its own response." `` |
| ` /properties/physical_card/anyOf ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /properties/physical_card/anyOf `

**0.61.0**

```json
[
  {
    "description": "A schema_version 1 engineering material card in SI units (see docs/physical-material-cards.md).",
    "type": "object"
  },
  {
    "type": "null"
  }
]
```

**0.73.0**

```json
[
  {
    "description": "A schema_version 1, 2, 3 or 4 engineering material card in SI units (see docs/physical-material-cards.md). Version 2 adds a basis, a direction and a test method per property, and more property kinds. Version 3 adds grain directions across the rolling direction, compressive yield and bearing strength, compression modulus, and a product form and thickness range per property. Version 4 adds diameter, cross-section area and temperature ranges, a casting class and location, transverse and diagonal directions, reduction of area, Poisson's ratio alone and a secondary modulus, and lets a value repeat for another thickness or test method.",
    "type": "object"
  },
  {
    "type": "null"
  }
]
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/CardValidation/properties/missing_condition_fields/description ` | ` "Per property kind: the condition fields it lacks." ` | `` "Per property label: the condition fields it lacks. A label is the property's kind, then\nwhat tells its repeats apart (`tensile_strength:z`, `hardness:shore_a`)." `` |
| ` /$defs/CardValidation/properties/unspecified_basis ` | **Not present** | ` {"description": "The labels of the properties that don't say their basis (minimum, typical, ...).", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/CardValidation/properties/unspecified_conditions/description ` | ` "The property kinds given without every condition they hold at (temperature, state, and\nmoisture for wood or strain rate for polymers)." ` | ` "The labels of the properties given without every condition they hold at (temperature,\nstate, moisture for wood, strain rate for polymers, a heat deflection value's load)." ` |
| ` /$defs/CardValidation/required ` | ` ["schema_version", "property_kinds", "isotropic_moduli", "unspecified_conditions", "missing_condition_fields", "source_review_required", "analysis_solver_available", "rendering_properties_available"] ` | ` ["schema_version", "property_kinds", "isotropic_moduli", "unspecified_conditions", "missing_condition_fields", "unspecified_basis", "source_review_required", "analysis_solver_available", "rendering_properties_available"] ` |

Native metadata comparison only; runtime compatibility is not verified.
