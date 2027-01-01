{
  "referenceBackend": "solidcraft",
  "referenceCategory": "material",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "material.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/material.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/material.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/material.list.json)

## Input JSON Schema

\`material.list\` takes no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`material.list` takes no parameters.",
  "title": "MaterialListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`material.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` materials ` | ` array ` of ([` ListedMaterial `](#output-json-schema-type-listedmaterial)) | Yes | The built-in materials, then the design's own. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` materials `

- ` Array item ` — [` ListedMaterial `](#output-json-schema-type-listedmaterial)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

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


#### Output JSON Schema type ListedMaterial

` object ` \| [` MaterialReply `](#output-json-schema-type-materialreply)

A material in the list.

- ` anyOf 1 ` — ` object `: A built-in material.
    - ` density_g_cm3 ` — ` number ` (required in this object): Its density (g/cm³). format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` name ` — ` string ` (required in this object)
- ` anyOf 2 ` — [` MaterialReply `](#output-json-schema-type-materialreply): One this design defines, with \`user\` true, its look and its physical card when it has one.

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


#### Output JSON Schema type MaterialReply

` object `

What \`material.create\` and \`material.edit\` return: the material as the design now defines it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearance ` | [` LookReply `](#output-json-schema-type-lookreply) \| ` null ` | Yes | The default look; \`null\` when it has none. |  |
| ` density_g_cm3 ` | ` number ` | Yes | The assigned density (g/cm³), the one masses use. | format: ` "double" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` user ` | ` boolean ` | Yes | Always true: a material this design defines. |  |
| ` bodies ` | ` array \| null ` | No | After an edit: the bodies the material is assigned to. |  |
| ` density_comparison ` | [` DensityComparison `](#output-json-schema-type-densitycomparison) \| ` null ` | No | How the card's measured density compares with the assigned one, when the card gives one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` physical_card ` | ` not specified ` | No | Its physical card, when it has one. |  |
| ` physical_validation ` | [` CardValidation `](#output-json-schema-type-cardvalidation) \| ` null ` | No | The card's check, when it has a card. |  |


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
    "ListedMaterial": {
      "anyOf": [
        {
          "description": "A built-in material.",
          "properties": {
            "density_g_cm3": {
              "description": "Its density (g/cm³).",
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "name": {
              "type": "string"
            }
          },
          "required": [
            "name",
            "density_g_cm3"
          ],
          "type": "object"
        },
        {
          "$ref": "#/$defs/MaterialReply",
          "description": "One this design defines, with `user` true, its look and its physical card when it has\none."
        }
      ],
      "description": "A material in the list."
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
    "MaterialReply": {
      "description": "What `material.create` and `material.edit` return: the material as the design now defines it.",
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
        "bodies": {
          "description": "After an edit: the bodies the material is assigned to.",
          "items": {
            "type": "string"
          },
          "type": [
            "array",
            "null"
          ]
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
          "description": "Its physical card, when it has one."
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
          "description": "Always true: a material this design defines.",
          "type": "boolean"
        }
      },
      "required": [
        "name",
        "density_g_cm3",
        "appearance",
        "user"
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
  "description": "What `material.list` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "materials": {
      "description": "The built-in materials, then the design's own.",
      "items": {
        "$ref": "#/$defs/ListedMaterial"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "materials"
  ],
  "title": "MaterialListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ built-in and design-owned materials (user: true, look, optional physical_card/physical_validation/density_comparison). Read-only; candidate engineering records do not certify sources or supply a solver
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "material.list",
  "label": "List Materials",
  "panel": "",
  "params": "→ built-in and design-owned materials (user: true, look, optional physical_card/physical_validation/density_comparison). Read-only; candidate engineering records do not certify sources or supply a solver",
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
| 0.75.0 | unchanged | unchanged |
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
