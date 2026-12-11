{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.snap",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.snap.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.snap.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.snap.json)

## Input JSON Schema

What a click at a point in the sketch being edited would snap to or infer, best first: a point, a line's midpoint, a point on a curve, and horizontal or vertical alignment with the previous click. Changes nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | [` Point2 `](#input-json-schema-type-point2) \| ` null ` | Yes | The click, \[x, y\] in the sketch's coordinates, in mm. |  |
| ` from ` | [` Point2 `](#input-json-schema-type-point2) \| ` null ` | No | The previous click, \[x, y\]: horizontal and vertical alignment with it is offered. Default: none. |  |
| ` radius ` | ` number \| null ` | No | The snap distance in mm (a number of 0 or less, or of 1e9 or more, is read as the default). Default: 1. | default: ` null `; format: ` "double" ` |


### Structure: ` at `

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` null `

### Structure: ` from `

- ` anyOf 1 ` — [` Point2 `](#input-json-schema-type-point2)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type Point2

` array ` of (` number `) \| ` object `

A sketch point in mm: \[x, y\] or \{"x", "y"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "Point2": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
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
            }
          },
          "required": [
            "x",
            "y"
          ],
          "type": "object"
        }
      ],
      "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What a click at a point in the sketch being edited would snap to or infer, best first: a\npoint, a line's midpoint, a point on a curve, and horizontal or vertical alignment with the\nprevious click. Changes nothing.",
  "properties": {
    "at": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "type": "null"
        }
      ],
      "description": "The click, [x, y] in the sketch's coordinates, in mm."
    },
    "from": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point2"
        },
        {
          "type": "null"
        }
      ],
      "description": "The previous click, [x, y]: horizontal and vertical alignment with it is offered. Default:\nnone."
    },
    "radius": {
      "default": null,
      "description": "The snap distance in mm (a number of 0 or less, or of 1e9 or more, is read as the\ndefault). Default: 1.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "at"
  ],
  "title": "SnapParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.snap\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` snaps ` | ` array ` of ([` Snap `](#output-json-schema-type-snap)) | Yes | At most eight, best first: the first is what a click would use. |  |
| ` created ` | ` object ` | No | What the command added to its sketch: the ids the sketch has now and did not before. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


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

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` snaps `

- ` Array item ` — [` Snap `](#output-json-schema-type-snap)

### Referenced types

#### Output JSON Schema type Snap

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

One thing a click would snap to or infer.

- ` oneOf 1 ` — ` object `: An existing point (an end point, a centre, the origin): the click is made coincident.
    - ` at ` — ` array ` of (` number `) (required in this object): Where it is, \[x, y\]. minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` point ` — ` string ` (required in this object): The point's id.
    - ` type ` — ` "coincident" ` (required in this object)
- ` oneOf 2 ` — ` object `: The middle of a line.
    - ` at ` — ` array ` of (` number `) (required in this object): The middle, \[x, y\]. minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` curve ` — ` string ` (required in this object): The line's id.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "midpoint" ` (required in this object)
- ` oneOf 3 ` — ` object `: The nearest place on a curve.
    - ` at ` — ` array ` of (` number `) (required in this object): That place, \[x, y\]. minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` curve ` — ` string ` (required in this object): The curve's id.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "on_curve" ` (required in this object)
- ` oneOf 4 ` — ` object `: Level with the previous click (\`from\`).
    - ` at ` — ` array ` of (` number `) (required in this object): The click moved to that level, \[x, y\]. minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "horizontal" ` (required in this object)
- ` oneOf 5 ` — ` object `: Straight above or below the previous click (\`from\`).
    - ` at ` — ` array ` of (` number `) (required in this object): The click moved to that line, \[x, y\]. minItems: ` 2 `; maxItems: ` 2 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "vertical" ` (required in this object)

### Exact Output JSON Schema

```json
{
  "$defs": {
    "Snap": {
      "description": "One thing a click would snap to or infer.",
      "oneOf": [
        {
          "description": "An existing point (an end point, a centre, the origin): the click is made coincident.",
          "properties": {
            "at": {
              "description": "Where it is, [x, y].",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "point": {
              "description": "The point's id.",
              "type": "string"
            },
            "type": {
              "const": "coincident",
              "type": "string"
            }
          },
          "required": [
            "type",
            "point",
            "at"
          ],
          "type": "object"
        },
        {
          "description": "The middle of a line.",
          "properties": {
            "at": {
              "description": "The middle, [x, y].",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "curve": {
              "description": "The line's id.",
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "midpoint",
              "type": "string"
            }
          },
          "required": [
            "type",
            "curve",
            "at"
          ],
          "type": "object"
        },
        {
          "description": "The nearest place on a curve.",
          "properties": {
            "at": {
              "description": "That place, [x, y].",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "curve": {
              "description": "The curve's id.",
              "type": "string"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "on_curve",
              "type": "string"
            }
          },
          "required": [
            "type",
            "curve",
            "at"
          ],
          "type": "object"
        },
        {
          "description": "Level with the previous click (`from`).",
          "properties": {
            "at": {
              "description": "The click moved to that level, [x, y].",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "horizontal",
              "type": "string"
            }
          },
          "required": [
            "type",
            "at"
          ],
          "type": "object"
        },
        {
          "description": "Straight above or below the previous click (`from`).",
          "properties": {
            "at": {
              "description": "The click moved to that line, [x, y].",
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "vertical",
              "type": "string"
            }
          },
          "required": [
            "type",
            "at"
          ],
          "type": "object"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.snap` returns.",
  "properties": {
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
    "snaps": {
      "description": "At most eight, best first: the first is what a click would use.",
      "items": {
        "$ref": "#/$defs/Snap"
      },
      "type": "array"
    }
  },
  "required": [
    "snaps"
  ],
  "title": "SnapResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
at: [x,y], from?: [x,y] (previous click), radius?: mm (snap distance, default 1): what a click there would snap to and infer
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "snap",
  "id": "sketch.snap",
  "label": "Snap Inference",
  "panel": "",
  "params": "at: [x,y], from?: [x,y] (previous click), radius?: mm (snap distance, default 1): what a click there would snap to and infer",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/sketch.snap.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.snap.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.snap.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.snap.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.snap.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.snap.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.snap.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.snap.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.snap.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.snap.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.snap.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
