{
  "referenceBackend": "solidcraft",
  "referenceCategory": "material",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "material.properties.validate",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/material.properties.validate.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/material.properties.validate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/material.properties.validate.json)

## Input JSON Schema

Check an engineering material card: its numbers' consistency, the isotropic moduli they imply, and the conditions and sources still to review. Read-only: nothing is assigned or saved, and there is no analysis solver.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` card ` | ` object ` | Yes | A schema\_version 1, 2, 3 or 4 engineering material card in SI units (see docs/physical-material-cards.md). Version 2 adds a basis, a direction and a test method per property, and more property kinds. Version 3 adds grain directions across the rolling direction, compressive yield and bearing strength, compression modulus, and a product form and thickness range per property. Version 4 adds diameter, cross-section area and temperature ranges, a casting class and location, transverse and diagonal directions, reduction of area, Poisson's ratio alone and a secondary modulus, and lets a value repeat for another thickness or test method. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Check an engineering material card: its numbers' consistency, the isotropic moduli they\nimply, and the conditions and sources still to review. Read-only: nothing is assigned or\nsaved, and there is no analysis solver.",
  "properties": {
    "card": {
      "description": "A schema_version 1, 2, 3 or 4 engineering material card in SI units (see docs/physical-material-cards.md). Version 2 adds a basis, a direction and a test method per property, and more property kinds. Version 3 adds grain directions across the rolling direction, compressive yield and bearing strength, compression modulus, and a product form and thickness range per property. Version 4 adds diameter, cross-section area and temperature ranges, a casting class and location, transverse and diagonal directions, reduction of area, Poisson's ratio alone and a secondary modulus, and lets a value repeat for another thickness or test method.",
      "type": "object"
    }
  },
  "required": [
    "card"
  ],
  "title": "ValidateCardParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`material.properties.validate\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` valid ` | ` boolean ` | Yes | Always true: a card that isn't valid is refused. |  |
| ` validation ` | [` CardValidation `](#output-json-schema-type-cardvalidation) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `material.properties.validate` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "valid": {
      "description": "Always true: a card that isn't valid is refused.",
      "type": "boolean"
    },
    "validation": {
      "$ref": "#/$defs/CardValidation"
    }
  },
  "required": [
    "valid",
    "validation"
  ],
  "title": "CardValidated",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
card: schema_version 1, 2, 3 or 4 engineering material card in SI units. Returns numerical consistency, derived isotropic moduli, missing conditions, properties without a basis and sources needing review. Read-only; does not assign/save properties or provide an analysis solver. See docs/physical-material-cards.md
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "material",
  "id": "material.properties.validate",
  "label": "Validate Physical Material Data",
  "panel": "",
  "params": "card: schema_version 1, 2, 3 or 4 engineering material card in SI units. Returns numerical consistency, derived isotropic moduli, missing conditions, properties without a basis and sources needing review. Read-only; does not assign/save properties or provide an analysis solver. See docs/physical-material-cards.md",
  "ribbon": [
    {
      "group": "Materials",
      "in_menu": true,
      "label": "Validate Physical Material Data",
      "tab": "Manage"
    }
  ],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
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
