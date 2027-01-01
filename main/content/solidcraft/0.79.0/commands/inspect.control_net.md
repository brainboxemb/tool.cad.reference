{
  "referenceBackend": "solidcraft",
  "referenceCategory": "inspect",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "inspect.control_net",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/inspect.control_net.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/inspect.control_net.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/inspect.control_net.json)

## Input JSON Schema

The control nets of faces, drawn over the model; \`faces\` unless \`clear\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` add ` | ` boolean \| null ` | No | Keep the nets already shown. | default: ` null ` |
| ` clear ` | ` boolean \| null ` | No | Turn the analysis off. | default: ` null ` |
| ` faces ` | ` array \| null ` | No | Points on faces, each picking the nearest face of a visible body (1 to 100). | minItems: ` 1 `; maxItems: ` 100 ` |
| ` show ` | ` object \| null ` | No | What is drawn: \`points\` (a marker at each control point) and \`polygon\` (the lines joining them), each true unless false. |  |


### Structure: ` faces `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

### Structure: ` show `

- ` points ` — ` boolean \| null `: A marker at each control point. default: ` true `
- ` polygon ` — ` boolean \| null `: The lines joining neighbouring control points. default: ` true `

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
  "description": "The control nets of faces, drawn over the model; `faces` unless `clear`.",
  "properties": {
    "add": {
      "default": null,
      "description": "Keep the nets already shown.",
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
    "faces": {
      "description": "Points on faces, each picking the nearest face of a visible body (1 to 100).",
      "items": {
        "$ref": "#/$defs/Point3"
      },
      "maxItems": 100,
      "minItems": 1,
      "type": [
        "array",
        "null"
      ]
    },
    "show": {
      "additionalProperties": false,
      "description": "What is drawn: `points` (a marker at each control point) and `polygon` (the lines\njoining them), each true unless false.",
      "properties": {
        "points": {
          "default": true,
          "description": "A marker at each control point.",
          "type": [
            "boolean",
            "null"
          ]
        },
        "polygon": {
          "default": true,
          "description": "The lines joining neighbouring control points.",
          "type": [
            "boolean",
            "null"
          ]
        }
      },
      "type": [
        "object",
        "null"
      ]
    }
  },
  "title": "InspectNetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`inspect.control\_net\` returns: the nets shown, or the analysis turned off.

- ` anyOf 1 ` — [` ShownNets `](#output-json-schema-type-shownnets)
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


#### Output JSON Schema type ShownNet

` object `

One face whose control net is shown.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body, by name. |  |
| ` count ` | [` Uv `](#output-json-schema-type-uv) | Yes |  |  |
| ` degree ` | [` Uv `](#output-json-schema-type-uv) | Yes |  |  |
| ` drawn_points ` | ` integer ` | Yes | Markers drawn: one per control point, points that are one point drawn once; 0 without \`show.points\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` drawn_segments ` | ` integer ` | Yes | Polygon lines drawn: \`count.u × (count.v − 1) + count.v × (count.u − 1)\`; 0 without \`show.polygon\`. | minimum: ` 0 `; format: ` "uint" ` |
| ` face ` | ` integer ` | Yes | The face's index in the body. | minimum: ` 0 `; format: ` "uint" ` |
| ` face_name ` | ` string \| null ` | Yes | The face's name, when it has one. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ShownNets

` object `

The control nets shown after an \`inspect.control\_net\` call.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` nets ` | ` array ` of ([` ShownNet `](#output-json-schema-type-shownnet)) | Yes | Every net shown now (with \`add\`, those shown before too). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type Uv

` object `

One value for u and one for v.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` u ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` v ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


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
    "ShownNet": {
      "description": "One face whose control net is shown.",
      "properties": {
        "body": {
          "description": "The body, by name.",
          "type": "string"
        },
        "count": {
          "$ref": "#/$defs/Uv"
        },
        "degree": {
          "$ref": "#/$defs/Uv"
        },
        "drawn_points": {
          "description": "Markers drawn: one per control point, points that are one point drawn once; 0 without\n`show.points`.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "drawn_segments": {
          "description": "Polygon lines drawn: `count.u × (count.v − 1) + count.v × (count.u − 1)`; 0 without\n`show.polygon`.",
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
        "face_name": {
          "description": "The face's name, when it has one.",
          "type": [
            "string",
            "null"
          ]
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "body",
        "face",
        "face_name",
        "count",
        "degree",
        "drawn_points",
        "drawn_segments"
      ],
      "type": "object"
    },
    "ShownNets": {
      "description": "The control nets shown after an `inspect.control_net` call.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "nets": {
          "description": "Every net shown now (with `add`, those shown before too).",
          "items": {
            "$ref": "#/$defs/ShownNet"
          },
          "type": "array"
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
        "nets"
      ],
      "type": "object"
    },
    "Uv": {
      "description": "One value for u and one for v.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "u": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "v": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "u",
        "v"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/ShownNets"
    },
    {
      "$ref": "#/$defs/AnalysisCleared"
    }
  ],
  "description": "What `inspect.control_net` returns: the nets shown, or the analysis turned off.",
  "title": "InspectNetReply"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
faces: [[x,y,z]…] points on faces of visible bodies (1…100); show?: {points?: true (a marker at each control point), polygon?: true (the lines joining neighbouring control points along u and v)}; add?: true keeps the nets already shown; clear?: true turns the analysis off. → nets: [{body, face, face_name, count {u,v}, degree {u,v}, drawn_points, drawn_segments}] every net shown; the viewport draws them over the model. Each face must lie on a B-spline surface of its own (a trimmed face shows its whole surface's net)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "spline_cv",
  "id": "inspect.control_net",
  "label": "Control Net Analysis",
  "panel": "INSPECT",
  "params": "faces: [[x,y,z]…] points on faces of visible bodies (1…100); show?: {points?: true (a marker at each control point), polygon?: true (the lines joining neighbouring control points along u and v)}; add?: true keeps the nets already shown; clear?: true turns the analysis off. → nets: [{body, face, face_name, count {u,v}, degree {u,v}, drawn_points, drawn_segments}] every net shown; the viewport draws them over the model. Each face must lie on a B-spline surface of its own (a trimmed face shows its whole surface's net)",
  "ribbon": [
    {
      "group": "Surface Quality",
      "in_menu": true,
      "label": "Control Net Analysis",
      "tab": "Inspect"
    }
  ],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
