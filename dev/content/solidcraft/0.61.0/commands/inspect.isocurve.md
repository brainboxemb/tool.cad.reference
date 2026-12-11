{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "inspect.isocurve",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/inspect.isocurve.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/inspect.isocurve.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/inspect.isocurve.json)

## Input JSON Schema

The isoparametric curves of faces, u = const and v = const of each face's surface, cut to its trims; \`faces\` unless \`clear\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` add ` | ` boolean \| null ` | No | Keep the faces already shown. | default: ` null ` |
| ` clear ` | ` boolean \| null ` | No | Turn the analysis off. | default: ` null ` |
| ` count ` | ` integer \| null ` | No | How many curves each way (default 8; 1 to 100). | default: ` null `; minimum: ` 1 `; maximum: ` 100 ` |
| ` faces ` | ` array \| null ` | No |  | minItems: ` 1 `; maxItems: ` 100 ` |


### Structure: ` faces `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

### Referenced types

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
  "description": "The isoparametric curves of faces, u = const and v = const of each face's surface, cut to its\ntrims; `faces` unless `clear`.",
  "properties": {
    "add": {
      "default": null,
      "description": "Keep the faces already shown.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "clear": {
      "default": null,
      "description": "Turn the analysis off.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "count": {
      "default": null,
      "description": "How many curves each way (default 8; 1 to 100).",
      "maximum": 100,
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
    },
    "faces": {
      "items": {
        "$ref": "#/$defs/Point3"
      },
      "maxItems": 100,
      "minItems": 1,
      "type": [
        "array",
        "null"
      ]
    }
  },
  "title": "IsocurveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.isocurve\` returns: the curves, or the analysis turned off.

- ` anyOf 1 ` — [` Isocurves `](#output-json-schema-type-isocurves)
- ` anyOf 2 ` — [` AnalysisCleared `](#output-json-schema-type-analysiscleared)

### Referenced types

#### Output JSON Schema type AnalysisCleared

` object `

What a view analysis's \`clear\` returns.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` analysis ` | ` string ` | Yes | The analysis turned off. |  |
| ` cleared ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type IsoFace

` object `

One face whose isocurves are shown.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name. |  |
| ` count ` | ` integer ` | Yes | Curves asked for each way. | minimum: ` 0 `; format: ` "uint" ` |
| ` face ` | ` integer ` | Yes | The face's index in the body. | minimum: ` 0 `; format: ` "uint" ` |
| ` u_curves ` | ` integer ` | Yes | Curves along u (v = const) and along v (u = const), as cut to the face. | minimum: ` 0 `; format: ` "uint" ` |
| ` v_curves ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type Isocurves

` object `

The isocurves of the faces \`inspect.isocurve\` picked.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Each isoparametric curve as points along it, \`count\` each way per face. |  |
| ` faces ` | ` array ` of ([` IsoFace `](#output-json-schema-type-isoface)) | Yes | Each face picked. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "AnalysisCleared": {
      "description": "What a view analysis's `clear` returns.",
      "properties": {
        "analysis": {
          "description": "The analysis turned off.",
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
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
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
    "IsoFace": {
      "description": "One face whose isocurves are shown.",
      "properties": {
        "body": {
          "description": "The body, by name.",
          "type": "string"
        },
        "count": {
          "description": "Curves asked for each way.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "face": {
          "description": "The face's index in the body.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "u_curves": {
          "description": "Curves along u (v = const) and along v (u = const), as cut to the face.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "v_curves": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "body",
        "face",
        "count",
        "u_curves",
        "v_curves"
      ],
      "type": "object"
    },
    "Isocurves": {
      "description": "The isocurves of the faces `inspect.isocurve` picked.",
      "properties": {
        "curves": {
          "description": "Each isoparametric curve as points along it, `count` each way per face.",
          "items": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": "array"
          },
          "type": "array"
        },
        "faces": {
          "description": "Each face picked.",
          "items": {
            "$ref": "#/$defs/IsoFace"
          },
          "type": "array"
        },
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
        }
      },
      "required": [
        "curves",
        "faces"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/Isocurves"
    },
    {
      "$ref": "#/$defs/AnalysisCleared"
    }
  ],
  "description": "What `inspect.isocurve` returns: the curves, or the analysis turned off.",
  "title": "IsocurveReply"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
faces: [[x,y,z]…] points on faces (1…100); count?: whole number of curves each way, 1…100 (default 8); add?: true keeps the faces already shown; clear?: true turns the analysis off. → each face's isoparametric curves, u = const and v = const of its surface, evenly spaced across it and cut to its trims, as points (`curves`) and per face (`faces`); the viewport draws them
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "iso_analysis",
  "id": "inspect.isocurve",
  "label": "Isocurve Analysis",
  "panel": "INSPECT",
  "params": "faces: [[x,y,z]…] points on faces (1…100); count?: whole number of curves each way, 1…100 (default 8); add?: true keeps the faces already shown; clear?: true turns the analysis off. → each face's isoparametric curves, u = const and v = const of its surface, evenly spaced across it and cut to its trims, as points (`curves`) and per face (`faces`); the viewport draws them",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SKETCH"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/inspect.isocurve.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/inspect.isocurve.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/inspect.isocurve.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/inspect.isocurve.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/inspect.isocurve.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/inspect.isocurve.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/inspect.isocurve.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/inspect.isocurve.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/inspect.isocurve.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/inspect.isocurve.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/inspect.isocurve.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
