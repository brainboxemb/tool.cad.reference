{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.parameter_variants",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.parameter_variants.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.parameter_variants.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.parameter_variants.json)

## Input JSON Schema

Compare independent sets of parameter values, and of features switched on or off, without editing the design.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` variants ` | ` array ` of ([` ParameterVariant `](#input-json-schema-type-parametervariant)) | Yes | Candidates to evaluate, in order, each starting from the open design. | minItems: ` 1 `; maxItems: ` 12 ` |
| ` export ` | [` VariantExportParams `](#input-json-schema-type-variantexportparams) \| ` null ` | No | Export a selected variant from its rebuilt copy. |  |


### Structure: ` export `

- ` anyOf 1 ` — [` VariantExportParams `](#input-json-schema-type-variantexportparams)
- ` anyOf 2 ` — ` null `

### Structure: ` variants `

- ` Array item ` — [` ParameterVariant `](#input-json-schema-type-parametervariant)

### Referenced types

#### Input JSON Schema type ParameterVariant

` not specified ` \| ` not specified `

Give \`set\`, \`suppress\` or both.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | A unique nonblank label, at most 80 bytes. | minLength: ` 1 `; maxLength: ` 80 ` |
| ` set ` | ` object ` | No | One to 16 existing parameters. Expressions are evaluated together. | default: ` null ` |
| ` suppress ` | ` object ` | No | One to 16 existing features, each by name or by its id as text: true switches the feature off, false switches it on. Applied after \`set\`, so it wins over a configuration rule that a changed parameter switches. | default: ` null ` |


#### Input JSON Schema type VariantExportParams

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` paths ` | ` array ` of (` string `) | Yes | One .stl path, one .3mf path, or one of each. | minItems: ` 1 `; maxItems: ` 2 ` |
| ` variant ` | ` string ` | Yes | The name of one of the variants in this request. |  |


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
      "anyOf": [
        {
          "required": [
            "set"
          ]
        },
        {
          "required": [
            "suppress"
          ]
        }
      ],
      "description": "Give `set`, `suppress` or both.",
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
          "default": null,
          "description": "One to 16 existing parameters. Expressions are evaluated together.",
          "maxProperties": 16,
          "minProperties": 1,
          "type": "object"
        },
        "suppress": {
          "additionalProperties": {
            "type": "boolean"
          },
          "default": null,
          "description": "One to 16 existing features, each by name or by its id as text: true switches the feature\noff, false switches it on. Applied after `set`, so it wins over a configuration rule that\na changed parameter switches.",
          "maxProperties": 16,
          "minProperties": 1,
          "type": "object"
        }
      },
      "required": [
        "name"
      ],
      "type": "object"
    },
    "VariantExportParams": {
      "additionalProperties": false,
      "properties": {
        "paths": {
          "description": "One .stl path, one .3mf path, or one of each.",
          "items": {
            "type": "string"
          },
          "maxItems": 2,
          "minItems": 1,
          "type": "array"
        },
        "variant": {
          "description": "The name of one of the variants in this request.",
          "type": "string"
        }
      },
      "required": [
        "variant",
        "paths"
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
  "description": "Compare independent sets of parameter values, and of features switched on or off, without editing\nthe design.",
  "properties": {
    "export": {
      "anyOf": [
        {
          "$ref": "#/$defs/VariantExportParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "Export a selected variant from its rebuilt copy."
    },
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


#### Output JSON Schema type VariantMeshExports

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` files ` | ` array ` of ([` VariantMeshFile `](#output-json-schema-type-variantmeshfile)) | Yes |  |  |
| ` error ` | ` string \| null ` | No | Why no export was attempted. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type VariantMeshFile

` object ` \| ` object `



- ` anyOf 1 ` — ` object `
    - ` bytes ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint64" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` path ` — ` string ` (required in this object)
    - ` warnings ` — ` array ` of (` string `): What the export left out or changed, as \`file.export\` reports it: for example a body that collapses at the mesh's 32-bit precision and is missing from the file.
        - ` Array item ` — ` string `
- ` anyOf 2 ` — ` object `
    - ` error ` — ` string ` (required in this object)
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` path ` — ` string ` (required in this object)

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
| ` export ` | [` VariantMeshExports `](#output-json-schema-type-variantmeshexports) \| ` null ` | No | Present only for the variant selected for export. |  |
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
    "VariantMeshExports": {
      "properties": {
        "error": {
          "description": "Why no export was attempted.",
          "type": [
            "string",
            "null"
          ]
        },
        "files": {
          "items": {
            "$ref": "#/$defs/VariantMeshFile"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "files"
      ],
      "type": "object"
    },
    "VariantMeshFile": {
      "anyOf": [
        {
          "properties": {
            "bytes": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "path": {
              "type": "string"
            },
            "warnings": {
              "description": "What the export left out or changed, as `file.export` reports it: for example a body\nthat collapses at the mesh's 32-bit precision and is missing from the file.",
              "items": {
                "type": "string"
              },
              "type": "array"
            }
          },
          "required": [
            "path",
            "bytes"
          ],
          "type": "object"
        },
        {
          "properties": {
            "error": {
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "path": {
              "type": "string"
            }
          },
          "required": [
            "path",
            "error"
          ],
          "type": "object"
        }
      ]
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
        "export": {
          "anyOf": [
            {
              "$ref": "#/$defs/VariantMeshExports"
            },
            {
              "type": "null"
            }
          ],
          "description": "Present only for the variant selected for export."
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
variants: [{name, set?: {parameter: number | expression}, suppress?: {feature name or id: bool}}] (1 to 12; `set`, `suppress` or both, up to 16 existing parameters and 16 existing features each; suppress: true switches the feature off, false on, after `set`); export?: {variant: name, paths: [one .stl, one .3mf, or both]}. Rebuild each variant's changes in a separate copy of the open design. Returns baseline and ordered results with volume, mass, body counts and rebuild regressions. Export uses the selected copy without rebuilding it again. No edits are kept.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "params",
  "id": "inspect.parameter_variants",
  "label": "Compare Parameter Variants",
  "panel": "",
  "params": "variants: [{name, set?: {parameter: number | expression}, suppress?: {feature name or id: bool}}] (1 to 12; `set`, `suppress` or both, up to 16 existing parameters and 16 existing features each; suppress: true switches the feature off, false on, after `set`); export?: {variant: name, paths: [one .stl, one .3mf, or both]}. Rebuild each variant's changes in a separate copy of the open design. Returns baseline and ordered results with volume, mass, body counts and rebuild regressions. Export uses the selected copy without rebuilding it again. No edits are kept.",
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
| 0.79.0 (current) | metadata changed | input: modified, output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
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
