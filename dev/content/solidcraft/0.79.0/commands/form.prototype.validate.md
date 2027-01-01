{
  "referenceBackend": "solidcraft",
  "referenceCategory": "form",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "form.prototype.validate",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/form.prototype.validate.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/form.prototype.validate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/form.prototype.validate.json)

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
| ` seams ` | [` SeamContinuity `](#output-json-schema-type-seamcontinuity) \| ` null ` | Yes | The fitted patches' seams; \`None\` until the fit converted. | default: ` null ` |
| ` shape ` | [` CheckedShape `](#output-json-schema-type-checkedshape) \| ` null ` | Yes |  |  |
| ` smlib ` | [` CheckResult `](#output-json-schema-type-checkresult) | Yes |  |  |
| ` stage ` | [` CheckStage `](#output-json-schema-type-checkstage) | Yes |  |  |
| ` staged_forms_not_checked ` | ` integer ` | Yes | The active Form before any Finish boolean; staged Forms are outside this report. | minimum: ` 0 `; format: ` "uint" ` |
| ` tolerance_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Structure: ` fit `

- ` anyOf 1 ` — [` SampledFit `](#output-json-schema-type-sampledfit)
- ` anyOf 2 ` — ` null `

### Structure: ` seams `

- ` anyOf 1 ` — [` SeamContinuity `](#output-json-schema-type-seamcontinuity)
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


#### Output JSON Schema type SeamContinuity

` object `

How smoothly the fitted patches meet, measured by the kernel along every seam between two of them at \`stations\` even steps, the ends included.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_threshold_deg ` | ` number ` | Yes | A seam whose normal angle passes this is flagged, degrees. | format: ` "double" ` |
| ` curvature_threshold_per_mm ` | ` number ` | Yes | A seam whose curvature jump passes this is flagged, 1/mm. | format: ` "double" ` |
| ` kinds ` | ` array ` of ([` SeamRow `](#output-json-schema-type-seamrow)) | Yes | One row per kind of seam the Form has. |  |
| ` message ` | ` string \| null ` | Yes | Why the seams were not measured; then \`kinds\` is empty. |  |
| ` stations ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type SeamKind

` "regular" ` \| ` "beside_star_point" ` \| ` "ending_at_star_point" ` \| ` "crease" `

Which kind of seam between two fitted patches. A star point is a cage point where other than four edges meet (more than three on an open boundary).

- ` oneOf 1 ` — ` "regular" `: Neither patch touches a star point.
- ` oneOf 2 ` — ` "beside_star_point" `: A patch of it touches a star point, but the seam does not end at one.
- ` oneOf 3 ` — ` "ending_at_star_point" `: The seam ends at a star point.
- ` oneOf 4 ` — ` "crease" `: Between two cage faces whose shared edges are all creased: sharp by design, never flagged.

#### Output JSON Schema type SeamRow

` object `

One kind of seam: how many there are and how smoothly the patches meet across them.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` kind ` | [` SeamKind `](#output-json-schema-type-seamkind) | Yes |  |  |
| ` max_curvature_jump_per_mm ` | ` number ` | Yes | G2: the largest jump of the curvature across them, 1/mm. | format: ` "double" ` |
| ` max_normal_angle_deg ` | ` number ` | Yes | G1: the largest angle between the two patches' normals across these seams, degrees. | format: ` "double" ` |
| ` over_threshold ` | ` integer ` | Yes | Seams past either threshold of \[\`SeamContinuity\`\]. | minimum: ` 0 `; format: ` "uint" ` |
| ` seams ` | ` integer ` | Yes | Seams of this kind that measured. | minimum: ` 0 `; format: ` "uint" ` |
| ` unmeasured ` | ` integer ` | Yes | Seams of this kind of which no station measured. | minimum: ` 0 `; format: ` "uint" ` |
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
    },
    "SeamContinuity": {
      "description": "How smoothly the fitted patches meet, measured by the kernel along every seam between two of\nthem at `stations` even steps, the ends included.",
      "properties": {
        "angle_threshold_deg": {
          "description": "A seam whose normal angle passes this is flagged, degrees.",
          "format": "double",
          "type": "number"
        },
        "curvature_threshold_per_mm": {
          "description": "A seam whose curvature jump passes this is flagged, 1/mm.",
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kinds": {
          "description": "One row per kind of seam the Form has.",
          "items": {
            "$ref": "#/$defs/SeamRow"
          },
          "type": "array"
        },
        "message": {
          "description": "Why the seams were not measured; then `kinds` is empty.",
          "type": [
            "string",
            "null"
          ]
        },
        "stations": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "stations",
        "angle_threshold_deg",
        "curvature_threshold_per_mm",
        "kinds",
        "message"
      ],
      "type": "object"
    },
    "SeamKind": {
      "description": "Which kind of seam between two fitted patches. A star point is a cage point where other than\nfour edges meet (more than three on an open boundary).",
      "oneOf": [
        {
          "const": "regular",
          "description": "Neither patch touches a star point.",
          "type": "string"
        },
        {
          "const": "beside_star_point",
          "description": "A patch of it touches a star point, but the seam does not end at one.",
          "type": "string"
        },
        {
          "const": "ending_at_star_point",
          "description": "The seam ends at a star point.",
          "type": "string"
        },
        {
          "const": "crease",
          "description": "Between two cage faces whose shared edges are all creased: sharp by design, never flagged.",
          "type": "string"
        }
      ]
    },
    "SeamRow": {
      "description": "One kind of seam: how many there are and how smoothly the patches meet across them.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "kind": {
          "$ref": "#/$defs/SeamKind"
        },
        "max_curvature_jump_per_mm": {
          "description": "G2: the largest jump of the curvature across them, 1/mm.",
          "format": "double",
          "type": "number"
        },
        "max_normal_angle_deg": {
          "description": "G1: the largest angle between the two patches' normals across these seams, degrees.",
          "format": "double",
          "type": "number"
        },
        "over_threshold": {
          "description": "Seams past either threshold of [`SeamContinuity`].",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "seams": {
          "description": "Seams of this kind that measured.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unmeasured": {
          "description": "Seams of this kind of which no station measured.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "kind",
        "seams",
        "max_normal_angle_deg",
        "max_curvature_jump_per_mm",
        "over_threshold",
        "unmeasured"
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
    "seams": {
      "anyOf": [
        {
          "$ref": "#/$defs/SeamContinuity"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "The fitted patches' seams; `None` until the fit converted."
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
    "smlib",
    "seams"
  ],
  "title": "ValidationReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
tolerance?: active/saved Finish tolerance, 0.05 mm by default (the app's Forms CAD tolerance). Read-only checks of the active fitted Form before Finish booleans; staged Forms are counted but not checked. Reports sampled-fit metrics, conversion stage, shape kind, and separate record/SMLib passed, failed, not-supported or not-run coverage. Does not change Finish acceptance policy.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "form.prototype.validate",
  "label": "Check Form CAD",
  "panel": "",
  "params": "tolerance?: active/saved Finish tolerance, 0.05 mm by default (the app's Forms CAD tolerance). Read-only checks of the active fitted Form before Finish booleans; staged Forms are counted but not checked. Reports sampled-fit metrics, conversion stage, shape kind, and separate record/SMLib passed, failed, not-supported or not-run coverage. Does not change Finish acceptance policy.",
  "ribbon": [
    {
      "group": "Inspect",
      "in_menu": false,
      "label": "Check",
      "tab": "Form"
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
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | output: modified |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
