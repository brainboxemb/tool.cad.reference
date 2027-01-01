{
  "referenceBackend": "solidcraft",
  "referenceCategory": "material",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "material.inspect",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/material.inspect.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/material.inspect.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/material.inspect.json)

## Input JSON Schema

Read a material, built-in or this design's: its density, default look, contact properties and physical card, with the card's check and how its density compares. The design doesn't change.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` material ` | [` MaterialRef `](#input-json-schema-type-materialref) | Yes | A built-in material or one this design defines. |  |


### Referenced types

#### Input JSON Schema type MaterialRef

` string `

A material, by name (letter case doesn't matter).


### Exact Input JSON Schema

```json
{
  "$defs": {
    "MaterialRef": {
      "description": "A material, by name (letter case doesn't matter).",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Read a material, built-in or this design's: its density, default look, contact properties and physical card,\nwith the card's check and how its density compares. The design doesn't change.",
  "properties": {
    "material": {
      "$ref": "#/$defs/MaterialRef",
      "description": "A built-in material or one this design defines."
    }
  },
  "required": [
    "material"
  ],
  "title": "MaterialInspectParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`material.inspect\` returns. Unlike \[\`MaterialReply\`\], \`physical\_card\` is always there, \`null\` without a card.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearance ` | [` LookReply `](#output-json-schema-type-lookreply) \| ` null ` | Yes | The default look; \`null\` when it has none. |  |
| ` contact ` | [` MaterialContact `](#output-json-schema-type-materialcontact) \| ` null ` | Yes | How it touches others in a simulation (\`material.contact\`); \`null\` when it has no such values. |  |
| ` density_g_cm3 ` | ` number ` | Yes | The assigned density (g/cm³), the one masses use. | format: ` "double" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` physical_card ` | ` not specified ` | Yes | Its physical card; \`null\` when it has none. |  |
| ` user ` | ` boolean ` | Yes | Whether this design defines it (\`false\`: a built-in material). |  |
| ` density_comparison ` | [` DensityComparison `](#output-json-schema-type-densitycomparison) \| ` null ` | No | How the card's measured density compares with the assigned one, when the card gives one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` physical_validation ` | [` CardValidation `](#output-json-schema-type-cardvalidation) \| ` null ` | No | The card's check, when it has a card. |  |


### Structure: ` appearance `

- ` anyOf 1 ` — [` LookReply `](#output-json-schema-type-lookreply)
- ` anyOf 2 ` — ` null `

### Structure: ` contact `

- ` anyOf 1 ` — [` MaterialContact `](#output-json-schema-type-materialcontact)
- ` anyOf 2 ` — ` null `

### Structure: ` density_comparison `

- ` anyOf 1 ` — [` DensityComparison `](#output-json-schema-type-densitycomparison)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` physical_validation `

- ` anyOf 1 ` — [` CardValidation `](#output-json-schema-type-cardvalidation)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type CardModuli

` object `

The isotropic moduli a card's numbers imply.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bulk_pa ` | ` number ` | Yes |  | format: ` "double" ` |
| ` shear_pa ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CardValidation

` object `

What checking a card found.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` analysis_solver_available ` | ` boolean ` | Yes | Always false: there is no analysis solver. |  |
| ` isotropic_moduli ` | [` CardModuli `](#output-json-schema-type-cardmoduli) \| ` null ` | Yes | The shear and bulk moduli an isotropic card's numbers imply. |  |
| ` missing_condition_fields ` | ` object ` | Yes | Per property label: the condition fields it lacks. A label is the property's kind, then what tells its repeats apart (\`tensile\_strength:z\`, \`hardness:shore\_a\`). |  |
| ` property_kinds ` | ` array ` of (` string `) | Yes | The kinds of property the card gives. |  |
| ` rendering_properties_available ` | ` boolean ` | Yes | Always false: a card holds no rendering properties. |  |
| ` schema_version ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` source_review_required ` | ` array ` of (` string `) | Yes | The sources the card's properties cite, which still need review. |  |
| ` unspecified_basis ` | ` array ` of (` string `) | Yes | The labels of the properties that don't say their basis (minimum, typical, ...). |  |
| ` unspecified_conditions ` | ` array ` of (` string `) | Yes | The labels of the properties given without every condition they hold at (temperature, state, moisture for wood, strain rate for polymers, a heat deflection value's load). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type DensityComparison

` object `

A card's measured density against the material's assigned one.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` assigned_density_kg_m3 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` card_density_kg_m3 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` matches_within_relative_tolerance ` | ` boolean ` | Yes | Whether they agree within \`relative\_tolerance\`. |  |
| ` relative_difference ` | ` number ` | Yes | Their difference as a share of the larger. | format: ` "double" ` |
| ` relative_tolerance ` | ` number ` | Yes | Always 1e-9. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type EmissiveReply

` object `

A look's glow, as the appearance commands report it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` color ` | ` string ` | Yes | \`"#rrggbb"\`. |  |
| ` strength ` | ` number ` | Yes | Above 0; 1 gives off exactly that colour. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type LookReply

` object `

A look, as the appearance commands report it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` color ` | ` string ` | Yes | \`"#rrggbb"\`. |  |
| ` name ` | ` string ` | Yes | The library appearance's or recipe's name, or the look's label (\`Custom\` for a plain colour). |  |
| ` opacity ` | ` number ` | Yes | 0 (clear) to 1 (opaque). | format: ` "double" ` |
| ` emissive ` | [` EmissiveReply `](#output-json-schema-type-emissivereply) \| ` null ` | No | Its glow, when it has one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` pbr ` | [` PbrReply `](#output-json-schema-type-pbrreply) \| ` null ` | No | Its opaque PBR response, when it has one. |  |


#### Output JSON Schema type MaterialContact

` object `

A material's contact properties as \`material.contact\` and \`material.inspect\` return them.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dynamic_friction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` restitution ` | ` number ` | Yes |  | format: ` "double" ` |
| ` static_friction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PbrReply

` object `

A look's PBR response, as the appearance commands report it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dielectric_ior ` | ` number ` | Yes |  | format: ` "double" ` |
| ` metallic ` | ` number ` | Yes |  | format: ` "double" ` |
| ` roughness ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CardModuli": {
      "description": "The isotropic moduli a card's numbers imply.",
      "properties": {
        "bulk_pa": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "shear_pa": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "shear_pa",
        "bulk_pa"
      ],
      "type": "object"
    },
    "CardValidation": {
      "description": "What checking a card found.",
      "properties": {
        "analysis_solver_available": {
          "description": "Always false: there is no analysis solver.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "isotropic_moduli": {
          "anyOf": [
            {
              "$ref": "#/$defs/CardModuli"
            },
            {
              "type": "null"
            }
          ],
          "description": "The shear and bulk moduli an isotropic card's numbers imply."
        },
        "missing_condition_fields": {
          "additionalProperties": {
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "description": "Per property label: the condition fields it lacks. A label is the property's kind, then\nwhat tells its repeats apart (`tensile_strength:z`, `hardness:shore_a`).",
          "type": "object"
        },
        "property_kinds": {
          "description": "The kinds of property the card gives.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "rendering_properties_available": {
          "description": "Always false: a card holds no rendering properties.",
          "type": "boolean"
        },
        "schema_version": {
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        },
        "source_review_required": {
          "description": "The sources the card's properties cite, which still need review.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "unspecified_basis": {
          "description": "The labels of the properties that don't say their basis (minimum, typical, ...).",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "unspecified_conditions": {
          "description": "The labels of the properties given without every condition they hold at (temperature,\nstate, moisture for wood, strain rate for polymers, a heat deflection value's load).",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "schema_version",
        "property_kinds",
        "isotropic_moduli",
        "unspecified_conditions",
        "missing_condition_fields",
        "unspecified_basis",
        "source_review_required",
        "analysis_solver_available",
        "rendering_properties_available"
      ],
      "type": "object"
    },
    "DensityComparison": {
      "description": "A card's measured density against the material's assigned one.",
      "properties": {
        "assigned_density_kg_m3": {
          "format": "double",
          "type": "number"
        },
        "card_density_kg_m3": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "matches_within_relative_tolerance": {
          "description": "Whether they agree within `relative_tolerance`.",
          "type": "boolean"
        },
        "relative_difference": {
          "description": "Their difference as a share of the larger.",
          "format": "double",
          "type": "number"
        },
        "relative_tolerance": {
          "description": "Always 1e-9.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "assigned_density_kg_m3",
        "card_density_kg_m3",
        "relative_difference",
        "matches_within_relative_tolerance",
        "relative_tolerance"
      ],
      "type": "object"
    },
    "EmissiveReply": {
      "description": "A look's glow, as the appearance commands report it.",
      "properties": {
        "color": {
          "description": "`\"#rrggbb\"`.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "strength": {
          "description": "Above 0; 1 gives off exactly that colour.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "color",
        "strength"
      ],
      "type": "object"
    },
    "LookReply": {
      "description": "A look, as the appearance commands report it.",
      "properties": {
        "color": {
          "description": "`\"#rrggbb\"`.",
          "type": "string"
        },
        "emissive": {
          "anyOf": [
            {
              "$ref": "#/$defs/EmissiveReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its glow, when it has one."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "description": "The library appearance's or recipe's name, or the look's label (`Custom` for a plain\ncolour).",
          "type": "string"
        },
        "opacity": {
          "description": "0 (clear) to 1 (opaque).",
          "format": "double",
          "type": "number"
        },
        "pbr": {
          "anyOf": [
            {
              "$ref": "#/$defs/PbrReply"
            },
            {
              "type": "null"
            }
          ],
          "description": "Its opaque PBR response, when it has one."
        }
      },
      "required": [
        "name",
        "color",
        "opacity"
      ],
      "type": "object"
    },
    "MaterialContact": {
      "description": "A material's contact properties as `material.contact` and `material.inspect` return them.",
      "properties": {
        "dynamic_friction": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "restitution": {
          "format": "double",
          "type": "number"
        },
        "static_friction": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "static_friction",
        "dynamic_friction",
        "restitution"
      ],
      "type": "object"
    },
    "PbrReply": {
      "description": "A look's PBR response, as the appearance commands report it.",
      "properties": {
        "dielectric_ior": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "metallic": {
          "format": "double",
          "type": "number"
        },
        "roughness": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "metallic",
        "roughness",
        "dielectric_ior"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `material.inspect` returns. Unlike [`MaterialReply`], `physical_card` is always there,\n`null` without a card.",
  "properties": {
    "appearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LookReply"
        },
        {
          "type": "null"
        }
      ],
      "description": "The default look; `null` when it has none."
    },
    "contact": {
      "anyOf": [
        {
          "$ref": "#/$defs/MaterialContact"
        },
        {
          "type": "null"
        }
      ],
      "description": "How it touches others in a simulation (`material.contact`); `null` when it has no such values."
    },
    "density_comparison": {
      "anyOf": [
        {
          "$ref": "#/$defs/DensityComparison"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the card's measured density compares with the assigned one, when the card gives one."
    },
    "density_g_cm3": {
      "description": "The assigned density (g/cm³), the one masses use.",
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "physical_card": {
      "description": "Its physical card; `null` when it has none."
    },
    "physical_validation": {
      "anyOf": [
        {
          "$ref": "#/$defs/CardValidation"
        },
        {
          "type": "null"
        }
      ],
      "description": "The card's check, when it has a card."
    },
    "user": {
      "description": "Whether this design defines it (`false`: a built-in material).",
      "type": "boolean"
    }
  },
  "required": [
    "name",
    "density_g_cm3",
    "appearance",
    "contact",
    "user",
    "physical_card"
  ],
  "title": "MaterialInspected",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
material: built-in or design-owned name. Returns assigned density, default appearance, contact (friction and restitution, null when it has none), optional physical_card, validation and density comparison. Read-only; missing engineering data remains unknown and card density does not change mass
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "material",
  "id": "material.inspect",
  "label": "Inspect Physical Material",
  "panel": "",
  "params": "material: built-in or design-owned name. Returns assigned density, default appearance, contact (friction and restitution, null when it has none), optional physical_card, validation and density comparison. Read-only; missing engineering data remains unknown and card density does not change mass",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.79.0 (current) | unchanged | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | input: modified, output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
