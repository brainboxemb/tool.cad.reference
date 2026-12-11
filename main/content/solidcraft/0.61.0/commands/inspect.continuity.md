{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "inspect.continuity",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/inspect.continuity.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/inspect.continuity.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/inspect.continuity.json)

Continuity Analysis

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` add ` | ` boolean \| null ` | No | Preserve other measured seams, replacing only matching body/edge records. |  |
| ` angle_tolerance_deg ` | ` number ` | No | Normal angle tolerance in degrees. Default 1. | format: ` "double" ` |
| ` body ` | ` string \| null ` | No | Body name; otherwise visible bodies. At most 64 bodies in one call. |  |
| ` clear ` | ` boolean \| null ` | No |  |  |
| ` curvature_change_rate_tolerance_per_mm3 ` | ` number ` | No | Tolerance on the jump of that change's rate (G4) in inverse mm³. | format: ` "double" ` |
| ` curvature_change_tolerance_per_mm2 ` | ` number ` | No | Tolerance on the jump of the curvature's change across the seam (G3) in inverse mm². | format: ` "double" ` |
| ` curvature_tolerance_per_mm ` | ` number ` | No | Curvature tolerance in inverse mm. Default .01. | format: ` "double" ` |
| ` edges ` | ` array ` of ([` EdgePick `](#input-json-schema-type-edgepick)) | No | At most 512 edge indices or points. Empty/absent measures all seams. |  |
| ` gap_tolerance_mm ` | ` number ` | No | Positional tolerance in mm, 0…1e9 exclusive. Default .001. | format: ` "double" ` |
| ` samples ` | ` number ` | No | Integer stations per edge, 3…257. Default 33. | format: ` "double" ` |


### Structure: ` edges `

- ` Array item ` — [` EdgePick `](#input-json-schema-type-edgepick)

### Referenced types

#### Input JSON Schema type EdgePick

` object ` \| [` Point3 `](#input-json-schema-type-point3)



- ` anyOf 1 ` — ` object `
    - ` index ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
- ` anyOf 2 ` — [` Point3 `](#input-json-schema-type-point3)

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "EdgePick": {
      "anyOf": [
        {
          "properties": {
            "index": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "index"
          ],
          "type": "object"
        },
        {
          "$ref": "#/$defs/Point3"
        }
      ]
    },
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "add": {
      "description": "Preserve other measured seams, replacing only matching body/edge records.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "angle_tolerance_deg": {
      "description": "Normal angle tolerance in degrees. Default 1.",
      "format": "double",
      "type": "number"
    },
    "body": {
      "description": "Body name; otherwise visible bodies. At most 64 bodies in one call.",
      "type": [
        "string",
        "null"
      ]
    },
    "clear": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "curvature_change_rate_tolerance_per_mm3": {
      "description": "Tolerance on the jump of that change's rate (G4) in inverse mm³.",
      "format": "double",
      "type": "number"
    },
    "curvature_change_tolerance_per_mm2": {
      "description": "Tolerance on the jump of the curvature's change across the seam (G3) in inverse mm².",
      "format": "double",
      "type": "number"
    },
    "curvature_tolerance_per_mm": {
      "description": "Curvature tolerance in inverse mm. Default .01.",
      "format": "double",
      "type": "number"
    },
    "edges": {
      "description": "At most 512 edge indices or points. Empty/absent measures all seams.",
      "items": {
        "$ref": "#/$defs/EdgePick"
      },
      "type": "array"
    },
    "gap_tolerance_mm": {
      "description": "Positional tolerance in mm, 0…1e9 exclusive. Default .001.",
      "format": "double",
      "type": "number"
    },
    "samples": {
      "description": "Integer stations per edge, 3…257. Default 33.",
      "format": "double",
      "type": "number"
    }
  },
  "title": "ContinuityParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

This schema is composed with ` anyOf `. Each object variant is shown separately; the exact JSON Schema below remains authoritative.

### anyOf variant 1

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` analysis ` | ` string ` | Yes |  |  |
| ` cleared ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### anyOf variant 2

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` analysis ` | ` string ` | Yes |  |  |
| ` bodies ` | ` array ` of ([` BodyReport `](#output-json-schema-type-bodyreport)) | Yes |  |  |
| ` samples ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` summary ` | [` Summary `](#output-json-schema-type-summary) | Yes |  |  |
| ` tolerances ` | [` Tolerances `](#output-json-schema-type-tolerances) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |



### Referenced types

#### Output JSON Schema type BodyReport

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes |  |  |
| ` edges ` | ` array ` of ([` EdgeReport `](#output-json-schema-type-edgereport)) | Yes |  |  |
| ` skipped ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` unmeasured ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type EdgeReport

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curvature_change_jump_per_mm2 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_change_rate_jump_per_mm3 ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` curvature_jump_per_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` edge ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` gap_mm ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` length_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` normal_angle_deg ` | [` Metric `](#output-json-schema-type-metric) | Yes |  |  |
| ` order ` | ` string \| null ` | Yes | The highest continuity order met along the whole edge (\`g0\`…\`g4\`), null where the faces do not meet. |  |
| ` samples ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` verdict ` | [` Verdict `](#output-json-schema-type-verdict) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Metric

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes |  | minItems: ` 3 `; maxItems: ` 3 ` |
| ` edge_fraction ` | ` number ` | Yes |  | format: ` "double" ` |
| ` value ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Summary

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curvature_jump ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` edges ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` gap ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` orders ` | ` object ` | Yes | How many edges meet each order. |  |
| ` sharp ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` skipped ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` smooth ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` unmeasured ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` worst ` | [` Verdict `](#output-json-schema-type-verdict) \| ` null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Tolerances

` object `



| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle_deg ` | ` number ` | Yes |  | format: ` "double" ` |
| ` curvature_change_per_mm2 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` curvature_change_rate_per_mm3 ` | ` number ` | Yes |  | format: ` "double" ` |
| ` curvature_per_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` gap_mm ` | ` number ` | Yes |  | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Verdict

` string `

enum: ` ["smooth", "curvature_jump", "sharp", "gap"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BodyReport": {
      "properties": {
        "body": {
          "type": "string"
        },
        "edges": {
          "items": {
            "$ref": "#/$defs/EdgeReport"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "skipped": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unmeasured": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "body",
        "edges",
        "skipped",
        "unmeasured"
      ],
      "type": "object"
    },
    "EdgeReport": {
      "properties": {
        "curvature_change_jump_per_mm2": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_change_rate_jump_per_mm3": {
          "$ref": "#/$defs/Metric"
        },
        "curvature_jump_per_mm": {
          "$ref": "#/$defs/Metric"
        },
        "edge": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_mm": {
          "$ref": "#/$defs/Metric"
        },
        "length_mm": {
          "format": "double",
          "type": "number"
        },
        "normal_angle_deg": {
          "$ref": "#/$defs/Metric"
        },
        "order": {
          "description": "The highest continuity order met along the whole edge (`g0`…`g4`), null where the faces do\nnot meet.",
          "type": [
            "string",
            "null"
          ]
        },
        "samples": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "verdict": {
          "$ref": "#/$defs/Verdict"
        }
      },
      "required": [
        "edge",
        "length_mm",
        "samples",
        "gap_mm",
        "normal_angle_deg",
        "curvature_jump_per_mm",
        "curvature_change_jump_per_mm2",
        "curvature_change_rate_jump_per_mm3",
        "order",
        "verdict"
      ],
      "type": "object"
    },
    "Metric": {
      "properties": {
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "edge_fraction": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "value": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "at",
        "edge_fraction"
      ],
      "type": "object"
    },
    "Summary": {
      "properties": {
        "curvature_jump": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "edges": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "orders": {
          "additionalProperties": true,
          "description": "How many edges meet each order.",
          "type": "object"
        },
        "sharp": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "skipped": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "smooth": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "unmeasured": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "worst": {
          "anyOf": [
            {
              "$ref": "#/$defs/Verdict"
            },
            {
              "type": "null"
            }
          ]
        }
      },
      "required": [
        "edges",
        "smooth",
        "curvature_jump",
        "sharp",
        "gap",
        "skipped",
        "unmeasured",
        "orders",
        "worst"
      ],
      "type": "object"
    },
    "Tolerances": {
      "properties": {
        "angle_deg": {
          "format": "double",
          "type": "number"
        },
        "curvature_change_per_mm2": {
          "format": "double",
          "type": "number"
        },
        "curvature_change_rate_per_mm3": {
          "format": "double",
          "type": "number"
        },
        "curvature_per_mm": {
          "format": "double",
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "gap_mm": {
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "gap_mm",
        "angle_deg",
        "curvature_per_mm",
        "curvature_change_per_mm2",
        "curvature_change_rate_per_mm3"
      ],
      "type": "object"
    },
    "Verdict": {
      "enum": [
        "smooth",
        "curvature_jump",
        "sharp",
        "gap"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "properties": {
        "analysis": {
          "type": "string"
        },
        "cleared": {
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "param_warnings": {
          "items": {
            "type": "string"
          },
          "type": "array"
        }
      },
      "required": [
        "analysis",
        "cleared"
      ],
      "type": "object"
    },
    {
      "properties": {
        "analysis": {
          "type": "string"
        },
        "bodies": {
          "items": {
            "$ref": "#/$defs/BodyReport"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "param_warnings": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "samples": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "summary": {
          "$ref": "#/$defs/Summary"
        },
        "tolerances": {
          "$ref": "#/$defs/Tolerances"
        }
      },
      "required": [
        "analysis",
        "samples",
        "tolerances",
        "bodies",
        "summary"
      ],
      "type": "object"
    }
  ],
  "title": "ContinuityResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body?: name (default: the visible bodies); edges?: [x,y,z] points or {"index": i} (default: every edge of the body; a pick must match one body); samples?: 3…257 stations along each edge, ends included (default 33); gap_tolerance_mm? (default 0.001), angle_tolerance_deg? (default 1), curvature_tolerance_per_mm? (default 0.01), curvature_change_tolerance_per_mm2? (default 0.001), curvature_change_rate_tolerance_per_mm3? (default 0.0001); add?: true keeps the seams already shaded and adds these (measuring an edge again replaces it); clear?: true turns the analysis off. → each edge's worst gap (G0), normal angle (G1), curvature jump (G2), jump of the curvature's change across the seam dκ/ds (G3) and of that change's rate d²κ/ds² (G4), from the faces' exact derivatives, as {value, at: [x,y,z], edge_fraction}; its order (g0…g4: the highest every station meets within the tolerances, null where the faces do not meet), its verdict (smooth: g2 or better, curvature_jump, sharp or gap) and a summary; the seams are shaded in the viewport
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "continuity",
  "id": "inspect.continuity",
  "label": "Continuity Analysis",
  "panel": "INSPECT",
  "params": "body?: name (default: the visible bodies); edges?: [x,y,z] points or {\"index\": i} (default: every edge of the body; a pick must match one body); samples?: 3…257 stations along each edge, ends included (default 33); gap_tolerance_mm? (default 0.001), angle_tolerance_deg? (default 1), curvature_tolerance_per_mm? (default 0.01), curvature_change_tolerance_per_mm2? (default 0.001), curvature_change_rate_tolerance_per_mm3? (default 0.0001); add?: true keeps the seams already shaded and adds these (measuring an edge again replaces it); clear?: true turns the analysis off. → each edge's worst gap (G0), normal angle (G1), curvature jump (G2), jump of the curvature's change across the seam dκ/ds (G3) and of that change's rate d²κ/ds² (G4), from the faces' exact derivatives, as {value, at: [x,y,z], edge_fraction}; its order (g0…g4: the highest every station meets within the tolerances, null where the faces do not meet), its verdict (smooth: g2 or better, curvature_jump, sharp or gap) and a summary; the seams are shaded in the viewport",
  "shortcut": null,
  "state": {
    "checked": false,
    "pressed": false
  },
  "tab": "SURFACE"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/inspect.continuity.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.continuity.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/inspect.continuity.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/inspect.continuity.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/inspect.continuity.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/inspect.continuity.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/inspect.continuity.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/inspect.continuity.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/inspect.continuity.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/inspect.continuity.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/inspect.continuity.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
