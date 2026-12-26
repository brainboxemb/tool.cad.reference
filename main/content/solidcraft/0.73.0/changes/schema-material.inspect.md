{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "material.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-material.inspect.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/material.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/CardValidation/properties/missing_condition_fields/description ` | ` "Per property kind: the condition fields it lacks." ` | `` "Per property label: the condition fields it lacks. A label is the property's kind, then\nwhat tells its repeats apart (`tensile_strength:z`, `hardness:shore_a`)." `` |
| ` /$defs/CardValidation/properties/unspecified_basis ` | **Not present** | ` {"description": "The labels of the properties that don't say their basis (minimum, typical, ...).", "items": {"type": "string"}, "type": "array"} ` |
| ` /$defs/CardValidation/properties/unspecified_conditions/description ` | ` "The property kinds given without every condition they hold at (temperature, state, and\nmoisture for wood or strain rate for polymers)." ` | ` "The labels of the properties given without every condition they hold at (temperature,\nstate, moisture for wood, strain rate for polymers, a heat deflection value's load)." ` |
| ` /$defs/CardValidation/required ` | ` ["schema_version", "property_kinds", "isotropic_moduli", "unspecified_conditions", "missing_condition_fields", "source_review_required", "analysis_solver_available", "rendering_properties_available"] ` | ` ["schema_version", "property_kinds", "isotropic_moduli", "unspecified_conditions", "missing_condition_fields", "unspecified_basis", "source_review_required", "analysis_solver_available", "rendering_properties_available"] ` |

Native metadata comparison only; runtime compatibility is not verified.
