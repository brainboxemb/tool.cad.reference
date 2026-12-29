{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "inspect.curvature_map",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/inspect.curvature_map.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/inspect.curvature_map.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/inspect.curvature_map.json)

Curvature Map Analysis

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clear ` | ` boolean \| null ` | No |  |  |
| ` radius ` | ` number \| null ` | No | Radius in mm shown red, greater than 1e-6 and less than 1e9. Default a tenth of the largest model diagonal, or 10 mm for an empty model. | format: ` "double" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "clear": {
      "type": [
        "boolean",
        "null"
      ]
    },
    "radius": {
      "description": "Radius in mm shown red, greater than 1e-6 and less than 1e9.\nDefault a tenth of the largest model diagonal, or 10 mm for an empty model.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "title": "CurvatureParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` analysis ` | [` Analysis `](#output-json-schema-type-analysis) \| ` null ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` analysis `

- ` anyOf 1 ` — [` Analysis `](#output-json-schema-type-analysis)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Analysis

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `



- ` oneOf 1 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` stripes ` — ` number ` (required in this object): format: ` "double" `
    - ` type ` — ` "zebra" ` (required in this object)
- ` oneOf 2 ` — ` object `
    - ` angle ` — ` number ` (required in this object): format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` pull ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` type ` — ` "draft" ` (required in this object)
- ` oneOf 3 ` — ` object `
    - ` angle ` — ` number ` (required in this object): format: ` "double" `
    - ` angle_tolerance_deg ` — ` number ` (required in this object): format: ` "double" `
    - ` direction ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "overhang" ` (required in this object)
- ` oneOf 4 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` radius ` — ` number ` (required in this object): format: ` "double" `
    - ` type ` — ` "curvature" ` (required in this object)
- ` oneOf 5 ` — ` object `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "environment" ` (required in this object)
- ` oneOf 6 ` — ` object `
    - ` dir ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "access" ` (required in this object)
- ` oneOf 7 ` — ` object `: The thinnest and thickest wall wanted (mm), measurement method, focus mode and sharp-edge margin (mm).
    - ` edge_margin ` — ` number ` (required in this object): format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` focus ` — ` boolean ` (required in this object)
    - ` max ` — ` number \| null ` (required in this object): format: ` "double" `
    - ` method ` — [` ThicknessMethod `](#output-json-schema-type-thicknessmethod) (required in this object)
    - ` min ` — ` number ` (required in this object): format: ` "double" `
    - ` type ` — ` "thickness" ` (required in this object)

#### Output JSON Schema type ThicknessMethod

` "ray" ` \| ` "ball" `

How Thickness Analysis measures wall thickness behind each face point.

- ` oneOf 1 ` — ` "ray" `: Ray along the face's inward normal to the opposite face (default).
- ` oneOf 2 ` — ` "ball" `: Diameter of the largest inscribed sphere touching the face at the point (shrinking ball).

### Exact Output JSON Schema

```json
{
  "$defs": {
    "Analysis": {
      "oneOf": [
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "stripes": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "zebra",
              "type": "string"
            }
          },
          "required": [
            "type",
            "stripes"
          ],
          "type": "object"
        },
        {
          "properties": {
            "angle": {
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "pull": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": {
              "const": "draft",
              "type": "string"
            }
          },
          "required": [
            "type",
            "pull",
            "angle"
          ],
          "type": "object"
        },
        {
          "properties": {
            "angle": {
              "format": "double",
              "type": "number"
            },
            "angle_tolerance_deg": {
              "format": "double",
              "type": "number"
            },
            "direction": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "overhang",
              "type": "string"
            }
          },
          "required": [
            "type",
            "direction",
            "angle",
            "angle_tolerance_deg"
          ],
          "type": "object"
        },
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "radius": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "curvature",
              "type": "string"
            }
          },
          "required": [
            "type",
            "radius"
          ],
          "type": "object"
        },
        {
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "environment",
              "type": "string"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "properties": {
            "dir": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "access",
              "type": "string"
            }
          },
          "required": [
            "type",
            "dir"
          ],
          "type": "object"
        },
        {
          "description": "The thinnest and thickest wall wanted (mm), measurement method, focus mode and sharp-edge\nmargin (mm).",
          "properties": {
            "edge_margin": {
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "focus": {
              "type": "boolean"
            },
            "max": {
              "format": "double",
              "type": [
                "number",
                "null"
              ]
            },
            "method": {
              "$ref": "#/$defs/ThicknessMethod"
            },
            "min": {
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "thickness",
              "type": "string"
            }
          },
          "required": [
            "type",
            "min",
            "max",
            "method",
            "focus",
            "edge_margin"
          ],
          "type": "object"
        }
      ]
    },
    "ThicknessMethod": {
      "description": "How Thickness Analysis measures wall thickness behind each face point.",
      "oneOf": [
        {
          "const": "ray",
          "description": "Ray along the face's inward normal to the opposite face (default).",
          "type": "string"
        },
        {
          "const": "ball",
          "description": "Diameter of the largest inscribed sphere touching the face at the point (shrinking ball).",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "analysis": {
      "anyOf": [
        {
          "$ref": "#/$defs/Analysis"
        },
        {
          "type": "null"
        }
      ]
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
    "analysis"
  ],
  "title": "AnalysisResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
radius?: mm shown red (default: a tenth of the model's size); clear?: true turns the analysis off
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "curvature_map",
  "id": "inspect.curvature_map",
  "label": "Curvature Map Analysis",
  "panel": "INSPECT",
  "params": "radius?: mm shown red (default: a tenth of the model's size); clear?: true turns the analysis off",
  "ribbon": [
    {
      "group": "Surface Quality",
      "in_menu": false,
      "label": "Curvature",
      "tab": "Inspect"
    }
  ],
  "shortcut": null,
  "state": {
    "checked": false,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.77.0 (current) | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | output: modified |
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
