{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sketch.isoparametric_curve",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sketch.isoparametric_curve.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sketch.isoparametric_curve.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sketch.isoparametric_curve.json)

## Input JSON Schema

Add the curve of constant u or v through a point of a face to the active sketch, as a linked 3D curve. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | [` Point3 `](#input-json-schema-type-point3) | Yes | A point \[x, y, z\] in mm on the face: the curve passes through it. |  |
| ` body ` | ` string \| null ` | No | The face's body. Default: any body the point is on. Text only; anything else is read as left out. | default: ` null ` |
| ` direction ` | [` IsoDirection `](#input-json-schema-type-isodirection) | No | Which way the curve runs: u or v, or a direction \[x, y, z\]. Default: u. |  |


### Referenced types

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type IsoDirection

` string ` \| [` Direction3 `](#input-json-schema-type-direction3)

u or v (any case): along the face's parametric direction; or a direction \[x, y, z\].

- ` anyOf 1 ` — ` string `: enum: ` ["u", "v", "U", "V"] `
- ` anyOf 2 ` — [` Direction3 `](#input-json-schema-type-direction3)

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
    "Direction3": {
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
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
    },
    "IsoDirection": {
      "anyOf": [
        {
          "enum": [
            "u",
            "v",
            "U",
            "V"
          ],
          "type": "string"
        },
        {
          "$ref": "#/$defs/Direction3"
        }
      ],
      "description": "u or v (any case): along the face's parametric direction; or a direction [x, y, z]."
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
  "description": "Add the curve of constant u or v through a point of a face to the active sketch, as a linked\n3D curve. One undo step.",
  "properties": {
    "body": {
      "default": null,
      "description": "The face's body. Default: any body the point is on. Text only; anything else is read as\nleft out.",
      "type": [
        "string",
        "null"
      ]
    },
    "direction": {
      "$ref": "#/$defs/IsoDirection",
      "description": "Which way the curve runs: u or v, or a direction [x, y, z]. Default: u."
    },
    "face": {
      "$ref": "#/$defs/Point3",
      "description": "A point [x, y, z] in mm on the face: the curve passes through it."
    }
  },
  "required": [
    "face"
  ],
  "title": "IsoCurveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.intersection\_curve\`, \`sketch.spun\_profile\` and \`sketch.isoparametric\_curve\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the curves it made. |  |
| ` link ` | ` string ` | Yes | The link's id (\`j1\`). |  |
| ` points ` | ` array ` of (` string `) | Yes | The ids of the points it made. |  |
| ` wires ` | ` array ` of (` string `) | Yes | The ids of the wires it made. |  |
| ` created ` | ` not specified ` | No | What the command added to the sketch, as every sketch command reports it (the engine adds it): \`\{points, curves, constraints, dimensions\}\`, and \`wires\` when there are any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` points `

- ` Array item ` — ` string `

### Structure: ` wires `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.intersection_curve`, `sketch.spun_profile` and `sketch.isoparametric_curve`\nreturn.",
  "properties": {
    "created": {
      "description": "What the command added to the sketch, as every sketch command reports it (the engine adds\nit): `{points, curves, constraints, dimensions}`, and `wires` when there are any."
    },
    "curves": {
      "description": "The ids of the curves it made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "link": {
      "description": "The link's id (`j1`).",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "points": {
      "description": "The ids of the points it made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "wires": {
      "description": "The ids of the wires it made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "link",
    "curves",
    "points",
    "wires"
  ],
  "title": "SketchLinkResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
face: [x,y,z] point on the face (the curve passes through it), body?, direction?: u|v|[x,y,z] (default u): linked 3D curve. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "iso_curve",
  "id": "sketch.isoparametric_curve",
  "label": "Isoparametric Curve",
  "panel": "REFERENCE",
  "params": "face: [x,y,z] point on the face (the curve passes through it), body?, direction?: u|v|[x,y,z] (default u): linked 3D curve. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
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
| [0.57.0](../../0.57.0/commands/sketch.isoparametric_curve.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.isoparametric_curve.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.isoparametric_curve.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.isoparametric_curve.md) | metadata changed | input: modified |
| [0.52.0](../../0.52.0/commands/sketch.isoparametric_curve.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.isoparametric_curve.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.isoparametric_curve.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.isoparametric_curve.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.isoparametric_curve.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.isoparametric_curve.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.isoparametric_curve.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
