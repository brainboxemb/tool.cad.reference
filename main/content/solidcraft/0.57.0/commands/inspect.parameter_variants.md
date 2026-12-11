{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "inspect.parameter_variants",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/inspect.parameter_variants.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/inspect.parameter_variants.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/inspect.parameter_variants.json)

## Input JSON Schema

Compare independent sets of parameter values without editing the design.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` variants ` | ` array ` of ([` ParameterVariant `](#input-json-schema-type-parametervariant)) | Yes | Candidates to evaluate, in order, each starting from the open design. | minItems: ` 1 `; maxItems: ` 12 ` |


### Structure: ` variants `

- ` Array item ` — [` ParameterVariant `](#input-json-schema-type-parametervariant)

### Referenced types

#### Input JSON Schema type ParameterVariant

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | A unique nonblank label, at most 80 bytes. | minLength: ` 1 `; maxLength: ` 80 ` |
| ` set ` | ` object ` | Yes | One to 16 existing parameters. Expressions are evaluated together. |  |


#### Input JSON Schema type VariantValue

` number ` \| ` string `



- ` anyOf 1 ` — ` number `: format: ` "double" `
- ` anyOf 2 ` — ` string `: A nonblank expression, at most 1000 bytes. minLength: ` 1 `; maxLength: ` 1000 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "ParameterVariant": {
      "additionalProperties": false,
      "properties": {
        "name": {
          "description": "A unique nonblank label, at most 80 bytes.",
          "maxLength": 80,
          "minLength": 1,
          "type": "string"
        },
        "set": {
          "additionalProperties": {
            "$ref": "#/$defs/VariantValue"
          },
          "description": "One to 16 existing parameters. Expressions are evaluated together.",
          "maxProperties": 16,
          "minProperties": 1,
          "type": "object"
        }
      },
      "required": [
        "name",
        "set"
      ],
      "type": "object"
    },
    "VariantValue": {
      "anyOf": [
        {
          "format": "double",
          "type": "number"
        },
        {
          "description": "A nonblank expression, at most 1000 bytes.",
          "maxLength": 1000,
          "minLength": 1,
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Compare independent sets of parameter values without editing the design.",
  "properties": {
    "variants": {
      "description": "Candidates to evaluate, in order, each starting from the open design.",
      "items": {
        "$ref": "#/$defs/ParameterVariant"
      },
      "maxItems": 12,
      "minItems": 1,
      "type": "array"
    }
  },
  "required": [
    "variants"
  ],
  "title": "ParameterVariantsParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` baseline ` | [` VariantMetrics `](#output-json-schema-type-variantmetrics) | Yes |  |  |
| ` results ` | ` array ` of ([` VariantResult `](#output-json-schema-type-variantresult)) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` results `

- ` Array item ` — [` VariantResult `](#output-json-schema-type-variantresult)

### Referenced types

#### Output JSON Schema type FeatureFailed

` object `

A feature that fails at this value.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes |  |  |
| ` feature ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FeatureWarned

` object `

A feature that warns at this value.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` warning ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointFlipped

` object `

A joint origin whose z axis turned over.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` degrees ` | ` number ` | Yes | How far it turned, to 0.1°. | format: ` "double" ` |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` origin ` | [` JointSide `](#output-json-schema-type-jointside) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointLost

` object `

A joint that loses an origin (\`origin\`), or that the joint solve can no longer apply (no \`origin\`).

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` why ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` origin ` | [` JointSide `](#output-json-schema-type-jointside) \| ` null ` | No |  |  |


#### Output JSON Schema type JointSide

` string `

Which origin of a joint. enum: ` ["a", "b"] `


#### Output JSON Schema type SketchFailed

` object `

A sketch whose solve fails or folds at this value.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` failing ` | ` array ` of (` string `) | Yes | The constraints its solve can't meet. |  |
| ` folded ` | ` array ` of (` string `) | Yes | The constraints it meets only by flipping a triangle's turn or an offset's side. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` sketch ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SketchFlipped

` object `

A sketch whose plane turned over.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` degrees ` | ` number ` | Yes | How far its normal turned, to 0.1°. | format: ` "double" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` sketch ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SweepChanges

` object `

What changed at one value against the design as it is.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` failed ` | ` array ` of ([` FeatureFailed `](#output-json-schema-type-featurefailed)) | Yes | Features that build now and fail at this value. |  |
| ` joints_flipped ` | ` array ` of ([` JointFlipped `](#output-json-schema-type-jointflipped)) | Yes | Joints with an origin whose z axis turned more than 90° on its own part. |  |
| ` joints_lost ` | ` array ` of ([` JointLost `](#output-json-schema-type-jointlost)) | Yes | Joints that lose an origin, or that the joint solve can no longer apply. |  |
| ` sketches_failed ` | ` array ` of ([` SketchFailed `](#output-json-schema-type-sketchfailed)) | Yes | Sketches whose solve fails, or keeps a triangle's turn or an offset's side only by flipping it, where it doesn't now. |  |
| ` sketches_flipped ` | ` array ` of ([` SketchFlipped `](#output-json-schema-type-sketchflipped)) | Yes | Sketches whose plane's normal turned more than 90°. |  |
| ` warned ` | ` array ` of ([` FeatureWarned `](#output-json-schema-type-featurewarned)) | Yes | Features that warn at this value, with a warning they don't have now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type VariantMetrics

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` mass_g ` | ` number ` | Yes |  | format: ` "double" ` |
| ` open_bodies_skipped ` | ` integer ` | Yes | Open bodies are not included in volume or mass. | minimum: ` 0 `; format: ` "uint64" ` |
| ` unmeasured_bodies ` | ` integer ` | Yes | Bodies the measurement could not evaluate are not included in the totals. | minimum: ` 0 `; format: ` "uint" ` |
| ` volume_mm3 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type VariantResult

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ms ` | ` number ` | Yes | The time spent rebuilding, in ms. | format: ` "double" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` ok ` | ` boolean ` | Yes | Whether the candidate rebuilt, was measurable and introduced no regressions. |  |
| ` diagnostics ` | [` SweepChanges `](#output-json-schema-type-sweepchanges) \| ` null ` | No |  |  |
| ` error ` | ` string \| null ` | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` metrics ` | [` VariantMetrics `](#output-json-schema-type-variantmetrics) \| ` null ` | No |  |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "FeatureFailed": {
      "description": "A feature that fails at this value.",
      "properties": {
        "error": {
          "type": "string"
        },
        "feature": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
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
        "feature",
        "name",
        "error"
      ],
      "type": "object"
    },
    "FeatureWarned": {
      "description": "A feature that warns at this value.",
      "properties": {
        "feature": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "name": {
          "type": "string"
        },
        "warning": {
          "type": "string"
        }
      },
      "required": [
        "feature",
        "name",
        "warning"
      ],
      "type": "object"
    },
    "JointFlipped": {
      "description": "A joint origin whose z axis turned over.",
      "properties": {
        "degrees": {
          "description": "How far it turned, to 0.1°.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "origin": {
          "$ref": "#/$defs/JointSide"
        }
      },
      "required": [
        "joint",
        "name",
        "origin",
        "degrees"
      ],
      "type": "object"
    },
    "JointLost": {
      "description": "A joint that loses an origin (`origin`), or that the joint solve can no longer apply (no\n`origin`).",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "type": "string"
        },
        "origin": {
          "anyOf": [
            {
              "$ref": "#/$defs/JointSide"
            },
            {
              "type": "null"
            }
          ]
        },
        "why": {
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "why"
      ],
      "type": "object"
    },
    "JointSide": {
      "description": "Which origin of a joint.",
      "enum": [
        "a",
        "b"
      ],
      "type": "string"
    },
    "SketchFailed": {
      "description": "A sketch whose solve fails or folds at this value.",
      "properties": {
        "failing": {
          "description": "The constraints its solve can't meet.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "folded": {
          "description": "The constraints it meets only by flipping a triangle's turn or an offset's side.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "name": {
          "type": "string"
        },
        "sketch": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sketch",
        "name",
        "failing",
        "folded"
      ],
      "type": "object"
    },
    "SketchFlipped": {
      "description": "A sketch whose plane turned over.",
      "properties": {
        "degrees": {
          "description": "How far its normal turned, to 0.1°.",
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
        "sketch": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "sketch",
        "name",
        "degrees"
      ],
      "type": "object"
    },
    "SweepChanges": {
      "description": "What changed at one value against the design as it is.",
      "properties": {
        "failed": {
          "description": "Features that build now and fail at this value.",
          "items": {
            "$ref": "#/$defs/FeatureFailed"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joints_flipped": {
          "description": "Joints with an origin whose z axis turned more than 90° on its own part.",
          "items": {
            "$ref": "#/$defs/JointFlipped"
          },
          "type": "array"
        },
        "joints_lost": {
          "description": "Joints that lose an origin, or that the joint solve can no longer apply.",
          "items": {
            "$ref": "#/$defs/JointLost"
          },
          "type": "array"
        },
        "sketches_failed": {
          "description": "Sketches whose solve fails, or keeps a triangle's turn or an offset's side only by\nflipping it, where it doesn't now.",
          "items": {
            "$ref": "#/$defs/SketchFailed"
          },
          "type": "array"
        },
        "sketches_flipped": {
          "description": "Sketches whose plane's normal turned more than 90°.",
          "items": {
            "$ref": "#/$defs/SketchFlipped"
          },
          "type": "array"
        },
        "warned": {
          "description": "Features that warn at this value, with a warning they don't have now.",
          "items": {
            "$ref": "#/$defs/FeatureWarned"
          },
          "type": "array"
        }
      },
      "required": [
        "failed",
        "warned",
        "joints_lost",
        "joints_flipped",
        "sketches_flipped",
        "sketches_failed"
      ],
      "type": "object"
    },
    "VariantMetrics": {
      "properties": {
        "bodies": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "mass_g": {
          "format": "double",
          "type": "number"
        },
        "open_bodies_skipped": {
          "description": "Open bodies are not included in volume or mass.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "unmeasured_bodies": {
          "description": "Bodies the measurement could not evaluate are not included in the totals.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "volume_mm3": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "bodies",
        "open_bodies_skipped",
        "unmeasured_bodies",
        "volume_mm3",
        "mass_g"
      ],
      "type": "object"
    },
    "VariantResult": {
      "properties": {
        "diagnostics": {
          "anyOf": [
            {
              "$ref": "#/$defs/SweepChanges"
            },
            {
              "type": "null"
            }
          ]
        },
        "error": {
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "metrics": {
          "anyOf": [
            {
              "$ref": "#/$defs/VariantMetrics"
            },
            {
              "type": "null"
            }
          ]
        },
        "ms": {
          "description": "The time spent rebuilding, in ms.",
          "format": "double",
          "type": "number"
        },
        "name": {
          "type": "string"
        },
        "ok": {
          "description": "Whether the candidate rebuilt, was measurable and introduced no regressions.",
          "type": "boolean"
        }
      },
      "required": [
        "name",
        "ms",
        "ok"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "baseline": {
      "$ref": "#/$defs/VariantMetrics"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "results": {
      "items": {
        "$ref": "#/$defs/VariantResult"
      },
      "type": "array"
    }
  },
  "required": [
    "baseline",
    "results"
  ],
  "title": "ParameterVariants",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
variants: [{name, set: {parameter: number | expression}}] (1 to 12; up to 16 existing parameters each). Rebuild each set together in a separate copy of the open design. Returns baseline and ordered results with volume, mass, body counts and rebuild regressions. No edits are kept.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "params",
  "id": "inspect.parameter_variants",
  "label": "Compare Parameter Variants",
  "panel": "",
  "params": "variants: [{name, set: {parameter: number | expression}}] (1 to 12; up to 16 existing parameters each). Rebuild each set together in a separate copy of the open design. Returns baseline and ordered results with volume, mass, body counts and rebuild regressions. No edits are kept.",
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
| [0.61.0](../../0.61.0/commands/inspect.parameter_variants.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.parameter_variants.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/inspect.parameter_variants.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/inspect.parameter_variants.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/inspect.parameter_variants.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/inspect.parameter_variants.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/inspect.parameter_variants.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/inspect.parameter_variants.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/inspect.parameter_variants.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/inspect.parameter_variants.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/inspect.parameter_variants.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
