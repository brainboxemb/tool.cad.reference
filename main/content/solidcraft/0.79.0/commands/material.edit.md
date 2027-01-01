{
  "referenceBackend": "solidcraft",
  "referenceCategory": "material",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "material.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/material.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/material.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/material.edit.json)

## Input JSON Schema

Change a physical material this design defines: its name (its bodies and configuration cells follow), its density, its look or its card. A key left out keeps what the material has; with no look key at all, the whole look is kept. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` material ` | [` MaterialRef `](#input-json-schema-type-materialref) | Yes | The material, one this design defines; built-in materials can't be changed. |  |
| ` appearance ` | ` string \| null ` | No | The new look, a library appearance by name. Not with \`color\`. | default: ` null ` |
| ` color ` | [` Color `](#input-json-schema-type-color) \| ` null ` | No | The look's colour, \`"#rrggbb"\` or \[r, g, b\] (0–255), not with \`appearance\`. \`null\` clears the material's look, so its bodies show the default. |  |
| ` density_g_cm3 ` | [` Density `](#input-json-schema-type-density) | No | Its new density. |  |
| ` name ` | ` string \| null ` | No | Its new name, as for \`material.create\`. | default: ` null ` |
| ` opacity ` | [` Opacity `](#input-json-schema-type-opacity) | No | The new look's opacity. Without \`appearance\` or \`color\` it changes the material's current look: a material without one needs \`color\`, and a PBR look needs \`pbr: null\` too. |  |
| ` pbr ` | [` PbrParameters `](#input-json-schema-type-pbrparameters) \| ` null ` | No | The look's opaque PBR response; it needs \`appearance\` or \`color\` (in an edit, or a material that has a look), and an opaque look. \`null\` selects scalar shading. Left out, a library appearance keeps its own response. |  |
| ` physical_card ` | ` object ` \| ` null ` | No | A validated physical material card in SI units (see docs/physical-material-cards.md). The card's density never changes the assigned density. \`null\`: no card (an edit clears it). Left out: none for a new material; an edit keeps the current one. | default: ` null ` |


### Structure: ` color `

- ` anyOf 1 ` — [` Color `](#input-json-schema-type-color)
- ` anyOf 2 ` — ` null `

### Structure: ` pbr `

- ` anyOf 1 ` — [` PbrParameters `](#input-json-schema-type-pbrparameters)
- ` anyOf 2 ` — ` null `

### Structure: ` physical_card `

- ` anyOf 1 ` — ` object `: A schema\_version 1, 2, 3 or 4 engineering material card in SI units (see docs/physical-material-cards.md). Version 2 adds a basis, a direction and a test method per property, and more property kinds. Version 3 adds grain directions across the rolling direction, compressive yield and bearing strength, compression modulus, and a product form and thickness range per property. Version 4 adds diameter, cross-section area and temperature ranges, a casting class and location, transverse and diagonal directions, reduction of area, Poisson's ratio alone and a secondary modulus, and lets a value repeat for another thickness or test method.
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Color

` string ` \| ` array ` of (` number `)

A colour: "#rrggbb" or \[r, g, b\] with values 0–255.

- ` anyOf 1 ` — ` string `: pattern: ` "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*#*(?:[0-9A-Fa-f]{2}\|\\+[0-9A-Fa-f]){3}[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$" `
- ` anyOf 2 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: minimum: ` 0 `; maximum: ` 255 `

#### Input JSON Schema type Density

` number `

The density in g/cm³: above 0 and at most 1000. maximum: ` 1000 `; exclusiveMinimum: ` 0 `


#### Input JSON Schema type MaterialRef

` string `

A material, by name (letter case doesn't matter).


#### Input JSON Schema type Opacity

` number `

0 (clear) to 1 (opaque). minimum: ` 0 `; maximum: ` 1 `


#### Input JSON Schema type PbrParameters

` object `

An opaque PBR response. All three values are required.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dielectric_ior ` | ` number ` | Yes |  | minimum: ` 1 `; maximum: ` 3 ` |
| ` metallic ` | ` number ` | Yes |  | minimum: ` 0 `; maximum: ` 1 ` |
| ` roughness ` | ` number ` | Yes |  | minimum: ` 0.045 `; maximum: ` 1 ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "Color": {
      "anyOf": [
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*#*(?:[0-9A-Fa-f]{2}|\\+[0-9A-Fa-f]){3}[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "items": {
            "maximum": 255,
            "minimum": 0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      ],
      "description": "A colour: \"#rrggbb\" or [r, g, b] with values 0–255."
    },
    "Density": {
      "description": "The density in g/cm³: above 0 and at most 1000.",
      "exclusiveMinimum": 0,
      "maximum": 1000,
      "type": "number"
    },
    "MaterialRef": {
      "description": "A material, by name (letter case doesn't matter).",
      "type": "string"
    },
    "Opacity": {
      "description": "0 (clear) to 1 (opaque).",
      "maximum": 1,
      "minimum": 0,
      "type": "number"
    },
    "PbrParameters": {
      "additionalProperties": false,
      "description": "An opaque PBR response. All three values are required.",
      "properties": {
        "dielectric_ior": {
          "maximum": 3,
          "minimum": 1,
          "type": "number"
        },
        "metallic": {
          "maximum": 1,
          "minimum": 0,
          "type": "number"
        },
        "roughness": {
          "maximum": 1,
          "minimum": 0.045,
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
  "additionalProperties": false,
  "description": "Change a physical material this design defines: its name (its bodies and configuration cells\nfollow), its density, its look or its card. A key left out keeps what the material has; with\nno look key at all, the whole look is kept. One undo step.",
  "properties": {
    "appearance": {
      "default": null,
      "description": "The new look, a library appearance by name. Not with `color`.",
      "type": [
        "string",
        "null"
      ]
    },
    "color": {
      "anyOf": [
        {
          "$ref": "#/$defs/Color"
        },
        {
          "type": "null"
        }
      ],
      "description": "The look's colour, `\"#rrggbb\"` or [r, g, b] (0–255), not with `appearance`. `null` clears the material's look, so its bodies show the default."
    },
    "density_g_cm3": {
      "$ref": "#/$defs/Density",
      "description": "Its new density."
    },
    "material": {
      "$ref": "#/$defs/MaterialRef",
      "description": "The material, one this design defines; built-in materials can't be changed."
    },
    "name": {
      "default": null,
      "description": "Its new name, as for `material.create`.",
      "type": [
        "string",
        "null"
      ]
    },
    "opacity": {
      "$ref": "#/$defs/Opacity",
      "description": "The new look's opacity. Without `appearance` or `color` it changes the material's current\nlook: a material without one needs `color`, and a PBR look needs `pbr: null` too."
    },
    "pbr": {
      "anyOf": [
        {
          "$ref": "#/$defs/PbrParameters"
        },
        {
          "type": "null"
        }
      ],
      "description": "The look's opaque PBR response; it needs `appearance` or `color` (in an edit, or a material that has a look), and an opaque look. `null` selects scalar shading. Left out, a library appearance keeps its own response."
    },
    "physical_card": {
      "anyOf": [
        {
          "description": "A schema_version 1, 2, 3 or 4 engineering material card in SI units (see docs/physical-material-cards.md). Version 2 adds a basis, a direction and a test method per property, and more property kinds. Version 3 adds grain directions across the rolling direction, compressive yield and bearing strength, compression modulus, and a product form and thickness range per property. Version 4 adds diameter, cross-section area and temperature ranges, a casting class and location, transverse and diagonal directions, reduction of area, Poisson's ratio alone and a secondary modulus, and lets a value repeat for another thickness or test method.",
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "A validated physical material card in SI units (see docs/physical-material-cards.md). The card's density never changes the assigned density. `null`: no card (an edit clears it). Left out: none for a new material; an edit keeps the current one."
    }
  },
  "required": [
    "material"
  ],
  "title": "MaterialEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`material.create\` and \`material.edit\` return: the material as the design now defines it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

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


### Structure: ` appearance `

- ` anyOf 1 ` — [` LookReply `](#output-json-schema-type-lookreply)
- ` anyOf 2 ` — ` null `

### Structure: ` bodies `

- ` Array item ` — ` string `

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
  "title": "MaterialReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
material: a material defined in this design; name? (bodies and configuration cells follow); density_g_cm3?; appearance? | color?, opacity?, pbr? (as material.create; color: null clears the look). physical_card?: validated SI candidate record (omitted retains, null clears). Omitted appearance/color retains the entire current look; opacity? or pbr? alone change it (a PBR look made translucent needs pbr: null; a material without a look needs color)
```

```json
{
  "disabled_reason": "the design defines no physical materials (material.create)",
  "enabled": false,
  "icon": "material",
  "id": "material.edit",
  "label": "Edit Physical Material",
  "panel": "",
  "params": "material: a material defined in this design; name? (bodies and configuration cells follow); density_g_cm3?; appearance? | color?, opacity?, pbr? (as material.create; color: null clears the look). physical_card?: validated SI candidate record (omitted retains, null clears). Omitted appearance/color retains the entire current look; opacity? or pbr? alone change it (a PBR look made translucent needs pbr: null; a material without a look needs color)",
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
| 0.74.0 | unchanged | input: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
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
