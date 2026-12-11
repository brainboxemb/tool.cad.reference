{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.52.0",
  "title": "form.prototype.validate",
  "type": "reference",
  "url": "/solidcraft/0.52.0/commands/form.prototype.validate.html"
}

[Registry JSON](../../../../solidcraft/0.52.0/commands/form.prototype.validate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.52.0/describe/form.prototype.validate.json)

Check Form CAD

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` tolerance ` | ` number \| null ` | No |  | format: ` "double" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "tolerance": {
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "Validate",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` conversion ` | [` CheckResult `](#output-json-schema-type-checkresult) | Yes |  |  |
| ` fit ` | [` SampledFit `](#output-json-schema-type-sampledfit) \| ` null ` | Yes |  |  |
| ` record ` | [` CheckResult `](#output-json-schema-type-checkresult) | Yes |  |  |
| ` shape ` | [` CheckedShape `](#output-json-schema-type-checkedshape) \| ` null ` | Yes |  |  |
| ` smlib ` | [` CheckResult `](#output-json-schema-type-checkresult) | Yes |  |  |
| ` stage ` | [` CheckStage `](#output-json-schema-type-checkstage) | Yes |  |  |
| ` staged_forms_not_checked ` | ` integer ` | Yes | The active Form before any Finish boolean; staged Forms are outside this report. | minimum: ` 0 `; format: ` "uint" ` |
| ` tolerance_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` fit `

- ` anyOf 1 ` — [` SampledFit `](#output-json-schema-type-sampledfit)
- ` anyOf 2 ` — ` null `

### Structure: ` shape `

- ` anyOf 1 ` — [` CheckedShape `](#output-json-schema-type-checkedshape)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Output JSON Schema type CheckResult

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` message ` | ` string \| null ` | Yes |  |  |
| ` status ` | [` CheckStatus `](#output-json-schema-type-checkstatus) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CheckStage

` string `

enum: ` ["source", "fitting", "complete"] `


#### Output JSON Schema type CheckStatus

` string `

enum: ` ["passed", "failed", "not_supported", "not_run"] `


#### Output JSON Schema type CheckedShape

` string `

enum: ` ["solid", "surface"] `


#### Output JSON Schema type FitBasis

` string `

enum: ` ["subdivision_samples", "boundary_and_guide_samples"] `


#### Output JSON Schema type SampledFit

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` basis ` | [` FitBasis `](#output-json-schema-type-fitbasis) | Yes |  |  |
| ` patches ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` sampled_deviation_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` subdivision_level ` | ` integer \| null ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CheckResult": {
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "type": [
            "string",
            "null"
          ]
        },
        "status": {
          "$ref": "#/$defs/CheckStatus"
        }
      },
      "required": [
        "status",
        "message"
      ],
      "type": "object"
    },
    "CheckStage": {
      "enum": [
        "source",
        "fitting",
        "complete"
      ],
      "type": "string"
    },
    "CheckStatus": {
      "enum": [
        "passed",
        "failed",
        "not_supported",
        "not_run"
      ],
      "type": "string"
    },
    "CheckedShape": {
      "enum": [
        "solid",
        "surface"
      ],
      "type": "string"
    },
    "FitBasis": {
      "enum": [
        "subdivision_samples",
        "boundary_and_guide_samples"
      ],
      "type": "string"
    },
    "SampledFit": {
      "properties": {
        "basis": {
          "$ref": "#/$defs/FitBasis"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "patches": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "sampled_deviation_mm": {
          "format": "double",
          "type": "number"
        },
        "subdivision_level": {
          "format": "uint",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        }
      },
      "required": [
        "sampled_deviation_mm",
        "basis",
        "patches",
        "subdivision_level"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "conversion": {
      "$ref": "#/$defs/CheckResult"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fit": {
      "anyOf": [
        {
          "$ref": "#/$defs/SampledFit"
        },
        {
          "type": "null"
        }
      ]
    },
    "record": {
      "$ref": "#/$defs/CheckResult"
    },
    "shape": {
      "anyOf": [
        {
          "$ref": "#/$defs/CheckedShape"
        },
        {
          "type": "null"
        }
      ]
    },
    "smlib": {
      "$ref": "#/$defs/CheckResult"
    },
    "stage": {
      "$ref": "#/$defs/CheckStage"
    },
    "staged_forms_not_checked": {
      "description": "The active Form before any Finish boolean; staged Forms are outside this report.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "tolerance_mm": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "tolerance_mm",
    "staged_forms_not_checked",
    "stage",
    "shape",
    "fit",
    "conversion",
    "record",
    "smlib"
  ],
  "title": "ValidationReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
tolerance?: active/saved Finish tolerance, 0.01 mm by default. Read-only checks of the active fitted Form before Finish booleans; staged Forms are counted but not checked. Reports sampled-fit metrics, conversion stage, shape kind, and separate record/SMLib passed, failed, not-supported or not-run coverage. Does not change Finish acceptance policy.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "form.prototype.validate",
  "label": "Check Form CAD",
  "panel": "",
  "params": "tolerance?: active/saved Finish tolerance, 0.01 mm by default. Read-only checks of the active fitted Form before Finish booleans; staged Forms are counted but not checked. Reports sampled-fit metrics, conversion stage, shape kind, and separate record/SMLib passed, failed, not-supported or not-run coverage. Does not change Finish acceptance policy.",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/form.prototype.validate.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/form.prototype.validate.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/form.prototype.validate.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/form.prototype.validate.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/form.prototype.validate.md) | unchanged | output: modified |
| 0.52.0 (current) | added | not compared |

Metadata changes are not a compatibility guarantee.
