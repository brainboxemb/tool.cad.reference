{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.dimension_tolerance",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.dimension_tolerance.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.dimension_tolerance.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.dimension_tolerance.json)

## Input JSON Schema

Set, change or clear a sketch dimension's tolerance, its role and its count (RFC 0025), without typing its value again. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimension ` | ` string ` | Yes | The dimension: its constraint id or its parameter name. |  |
| ` count ` | ` integer \| null ` | No | How many like features it measures (\`4×\`), 2 to 10000, or null for one. Left out: unchanged. | default: ` null `; minimum: ` 2 `; maximum: ` 10000 `; format: ` "uint32" ` |
| ` role ` | [` RoleParam `](#input-json-schema-type-roleparam) \| ` null ` | No | \`normal\`, \`auxiliary\` (shown in parentheses) or \`exact\` (basic, in a box); an auxiliary or exact dimension takes no tolerance. Left out: unchanged. | default: ` null ` |
| ` sketch ` | [` SketchTarget `](#input-json-schema-type-sketchtarget) | No | The sketch (default: the one being edited). |  |
| ` tolerance ` | [` ToleranceParam `](#input-json-schema-type-toleranceparam) \| ` null ` | No | \`\{plus, minus\}\` deviations or \`\{upper, lower\}\` limits in the design's units (degrees for an angle), \`\{fit: "H7"\}\`, or null to take the tolerance away. Left out: unchanged. |  |


### Structure: ` role `

- ` anyOf 1 ` — [` RoleParam `](#input-json-schema-type-roleparam)
- ` anyOf 2 ` — ` null `

### Structure: ` tolerance `

- ` anyOf 1 ` — [` ToleranceParam `](#input-json-schema-type-toleranceparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FitToleranceParam

` object `

An ISO 286 fit code, e.g. \`"H7"\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fit ` | ` string ` | Yes |  |  |


#### Input JSON Schema type LimitsToleranceParam

` object `

Absolute upper and lower limits, in the drawing's units (degrees for an angle).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` lower ` | ` number ` | Yes |  | format: ` "double" ` |
| ` upper ` | ` number ` | Yes |  | format: ` "double" ` |


#### Input JSON Schema type PlusMinusToleranceParam

` object `

Symmetric or asymmetric deviations from the nominal, in the drawing's units (degrees for an angle).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` minus ` | ` number ` | Yes | Lower deviation below nominal (\`-minus\`, e.g. \`0.1\` for \`±0.1\`). | format: ` "double" ` |
| ` plus ` | ` number ` | Yes | Upper deviation above nominal (\`+plus\`). | format: ` "double" ` |


#### Input JSON Schema type RoleParam

` string `

A dimension's role. enum: ` ["normal", "auxiliary", "exact"] `


#### Input JSON Schema type SketchTarget

` integer ` \| ` string `

The sketch: its feature id or its name (default: the one being edited).

- ` anyOf 1 ` — ` integer `: minimum: ` 0 `
- ` anyOf 2 ` — ` string `

#### Input JSON Schema type ToleranceParam

[` PlusMinusToleranceParam `](#input-json-schema-type-plusminustoleranceparam) \| [` LimitsToleranceParam `](#input-json-schema-type-limitstoleranceparam) \| [` FitToleranceParam `](#input-json-schema-type-fittoleranceparam)

Tolerance or fit code on a single drawing dimension: \`\{plus, minus\}\` deviations, \`\{upper, lower\}\` limits, or \`\{fit: "H7"\}\`.

- ` anyOf 1 ` — [` PlusMinusToleranceParam `](#input-json-schema-type-plusminustoleranceparam)
- ` anyOf 2 ` — [` LimitsToleranceParam `](#input-json-schema-type-limitstoleranceparam)
- ` anyOf 3 ` — [` FitToleranceParam `](#input-json-schema-type-fittoleranceparam)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "FitToleranceParam": {
      "additionalProperties": false,
      "description": "An ISO 286 fit code, e.g. `\"H7\"`.",
      "properties": {
        "fit": {
          "type": "string"
        }
      },
      "required": [
        "fit"
      ],
      "type": "object"
    },
    "LimitsToleranceParam": {
      "additionalProperties": false,
      "description": "Absolute upper and lower limits, in the drawing's units (degrees for an angle).",
      "properties": {
        "lower": {
          "format": "double",
          "type": "number"
        },
        "upper": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "upper",
        "lower"
      ],
      "type": "object"
    },
    "PlusMinusToleranceParam": {
      "additionalProperties": false,
      "description": "Symmetric or asymmetric deviations from the nominal, in the drawing's units (degrees for an angle).",
      "properties": {
        "minus": {
          "description": "Lower deviation below nominal (`-minus`, e.g. `0.1` for `±0.1`).",
          "format": "double",
          "type": "number"
        },
        "plus": {
          "description": "Upper deviation above nominal (`+plus`).",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "plus",
        "minus"
      ],
      "type": "object"
    },
    "RoleParam": {
      "description": "A dimension's role.",
      "enum": [
        "normal",
        "auxiliary",
        "exact"
      ],
      "type": "string"
    },
    "SketchTarget": {
      "anyOf": [
        {
          "minimum": 0,
          "type": "integer"
        },
        {
          "type": "string"
        }
      ],
      "description": "The sketch: its feature id or its name (default: the one being edited)."
    },
    "ToleranceParam": {
      "anyOf": [
        {
          "$ref": "#/$defs/PlusMinusToleranceParam"
        },
        {
          "$ref": "#/$defs/LimitsToleranceParam"
        },
        {
          "$ref": "#/$defs/FitToleranceParam"
        }
      ],
      "description": "Tolerance or fit code on a single drawing dimension: `{plus, minus}` deviations,\n`{upper, lower}` limits, or `{fit: \"H7\"}`."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set, change or clear a sketch dimension's tolerance, its role and its count (RFC 0025), without\ntyping its value again. One undo step.",
  "properties": {
    "count": {
      "default": null,
      "description": "How many like features it measures (`4×`), 2 to 10000, or null for one. Left out: unchanged.",
      "format": "uint32",
      "maximum": 10000,
      "minimum": 2,
      "type": [
        "integer",
        "null"
      ]
    },
    "dimension": {
      "description": "The dimension: its constraint id or its parameter name.",
      "type": "string"
    },
    "role": {
      "anyOf": [
        {
          "$ref": "#/$defs/RoleParam"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "`normal`, `auxiliary` (shown in parentheses) or `exact` (basic, in a box); an auxiliary or\nexact dimension takes no tolerance. Left out: unchanged."
    },
    "sketch": {
      "$ref": "#/$defs/SketchTarget",
      "description": "The sketch (default: the one being edited)."
    },
    "tolerance": {
      "anyOf": [
        {
          "$ref": "#/$defs/ToleranceParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "`{plus, minus}` deviations or `{upper, lower}` limits in the design's units (degrees for an\nangle), `{fit: \"H7\"}`, or null to take the tolerance away. Left out: unchanged."
    }
  },
  "required": [
    "dimension"
  ],
  "title": "DimensionToleranceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.dimension\_tolerance\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` boolean ` | Yes | Whether anything changed. |  |
| ` count ` | ` integer \| null ` | Yes | How many like features it measures; null for one. | minimum: ` 0 `; format: ` "uint32" ` |
| ` dimension ` | ` string ` | Yes | The dimension's constraint id. |  |
| ` role ` | [` RoleParam `](#output-json-schema-type-roleparam) | Yes | \`normal\`, \`auxiliary\` or \`exact\`. |  |
| ` tolerance ` | ` not specified ` | Yes | The tolerance as saved: deviations and limits in mm, or radians for an angle; null for none. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` created `

- ` constraints ` — ` array ` of (` string `) (required in this object): Constraint ids, dimensions not among them.
    - ` Array item ` — ` string `
- ` curves ` — ` array ` of (` string `) (required in this object): Curve ids.
    - ` Array item ` — ` string `
- ` dimensions ` — ` array ` of (` string `) (required in this object): Dimension ids.
    - ` Array item ` — ` string `
- ` points ` — ` array ` of (` string `) (required in this object): Point ids.
    - ` Array item ` — ` string `
- ` wires ` — ` array ` of (` string `): The ids of 3D curves, when the command made any.
    - ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type RoleParam

` string `

A dimension's role. enum: ` ["normal", "auxiliary", "exact"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "RoleParam": {
      "description": "A dimension's role.",
      "enum": [
        "normal",
        "auxiliary",
        "exact"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.dimension_tolerance` returns.",
  "properties": {
    "changed": {
      "description": "Whether anything changed.",
      "type": "boolean"
    },
    "count": {
      "description": "How many like features it measures; null for one.",
      "format": "uint32",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "created": {
      "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
      "properties": {
        "constraints": {
          "description": "Constraint ids, dimensions not among them.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "curves": {
          "description": "Curve ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "dimensions": {
          "description": "Dimension ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "points": {
          "description": "Point ids.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "wires": {
          "description": "The ids of 3D curves, when the command made any.",
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "points",
        "curves",
        "constraints",
        "dimensions"
      ],
      "type": "object"
    },
    "dimension": {
      "description": "The dimension's constraint id.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "role": {
      "$ref": "#/$defs/RoleParam",
      "description": "`normal`, `auxiliary` or `exact`."
    },
    "tolerance": {
      "description": "The tolerance as saved: deviations and limits in mm, or radians for an angle; null for none."
    }
  },
  "required": [
    "dimension",
    "tolerance",
    "role",
    "count",
    "changed"
  ],
  "title": "DimensionToleranceResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
sketch?: id|name (default active); dimension: constraint id or parameter name; tolerance?: {plus, minus} | {upper, lower} (design units, degrees for an angle) | {fit: "H7"} | null (none); role?: normal|auxiliary|exact; count?: 2..10000 | null → the tolerance as saved (mm or radians), role, count, changed. Sets a dimension's tolerance without typing its value again (RFC 0025). One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "sketch.dimension_tolerance",
  "label": "Dimension Tolerance",
  "panel": "",
  "params": "sketch?: id|name (default active); dimension: constraint id or parameter name; tolerance?: {plus, minus} | {upper, lower} (design units, degrees for an angle) | {fit: \"H7\"} | null (none); role?: normal|auxiliary|exact; count?: 2..10000 | null → the tolerance as saved (mm or radians), role, count, changed. Sets a dimension's tolerance without typing its value again (RFC 0025). One undo step",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
