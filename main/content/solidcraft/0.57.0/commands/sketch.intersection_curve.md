{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "sketch.intersection_curve",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/sketch.intersection_curve.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/sketch.intersection_curve.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/sketch.intersection_curve.json)

## Input JSON Schema

Add where two pieces of model geometry meet to the active sketch, as a linked 3D curve. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` a ` | [` IntersectionSideA `](#input-json-schema-type-intersectionsidea) | Yes | The first side: a body, a face or a curve of another sketch. |  |
| ` b ` | [` IntersectionSideB `](#input-json-schema-type-intersectionsideb) | Yes | The second side, of the same forms. |  |


### Referenced types

#### Input JSON Schema type IntersectionSideA

` string ` \| ` object ` \| ` object ` \| ` object `

A body \`\{"body": name\}\` (or its name as text), a face \`\{"face": \[x, y, z\], "body"?\}\` (the face through that point), or a curve of another sketch \`\{"sketch": id or name, "curve": id\}\`, which stands for its extrusion along that sketch's normal.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` object `
    - ` body ` — ` string ` (required in this object)
- ` anyOf 3 ` — ` object `
    - ` body ` — ` string `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 4 ` — ` object `
    - ` curve ` — ` string ` (required in this object)
    - ` sketch ` — ` number \| string ` (required in this object)

#### Input JSON Schema type IntersectionSideB

` string ` \| ` object ` \| ` object ` \| ` object `

A body \`\{"body": name\}\` (or its name as text), a face \`\{"face": \[x, y, z\], "body"?\}\` (the face through that point), or a curve of another sketch \`\{"sketch": id or name, "curve": id\}\`, which stands for its extrusion along that sketch's normal.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` object `
    - ` body ` — ` string ` (required in this object)
- ` anyOf 3 ` — ` object `
    - ` body ` — ` string `
    - ` face ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 4 ` — ` object `
    - ` curve ` — ` string ` (required in this object)
    - ` sketch ` — ` number \| string ` (required in this object)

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
    "IntersectionSideA": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "properties": {
            "body": {
              "type": "string"
            }
          },
          "required": [
            "body"
          ],
          "type": "object"
        },
        {
          "properties": {
            "body": {
              "type": "string"
            },
            "face": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        },
        {
          "properties": {
            "curve": {
              "type": "string"
            },
            "sketch": {
              "type": [
                "number",
                "string"
              ]
            }
          },
          "required": [
            "sketch",
            "curve"
          ],
          "type": "object"
        }
      ],
      "description": "A body `{\"body\": name}` (or its name as text), a face `{\"face\": [x, y, z], \"body\"?}` (the face through that point), or a curve of another sketch `{\"sketch\": id or name, \"curve\": id}`, which stands for its extrusion along that sketch's normal."
    },
    "IntersectionSideB": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "properties": {
            "body": {
              "type": "string"
            }
          },
          "required": [
            "body"
          ],
          "type": "object"
        },
        {
          "properties": {
            "body": {
              "type": "string"
            },
            "face": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        },
        {
          "properties": {
            "curve": {
              "type": "string"
            },
            "sketch": {
              "type": [
                "number",
                "string"
              ]
            }
          },
          "required": [
            "sketch",
            "curve"
          ],
          "type": "object"
        }
      ],
      "description": "A body `{\"body\": name}` (or its name as text), a face `{\"face\": [x, y, z], \"body\"?}` (the face through that point), or a curve of another sketch `{\"sketch\": id or name, \"curve\": id}`, which stands for its extrusion along that sketch's normal."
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
  "description": "Add where two pieces of model geometry meet to the active sketch, as a linked 3D curve. One\nundo step.",
  "properties": {
    "a": {
      "$ref": "#/$defs/IntersectionSideA",
      "description": "The first side: a body, a face or a curve of another sketch."
    },
    "b": {
      "$ref": "#/$defs/IntersectionSideB",
      "description": "The second side, of the same forms."
    }
  },
  "required": [
    "a",
    "b"
  ],
  "title": "IntersectionCurveParams",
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
a, b: {body} | {face: [x,y,z], body?} | {sketch, curve} (a curve of another sketch, standing in for its extrusion along that sketch's normal): where they meet, as linked 3D curves. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "intersection_curve",
  "id": "sketch.intersection_curve",
  "label": "Intersection Curve",
  "panel": "REFERENCE",
  "params": "a, b: {body} | {face: [x,y,z], body?} | {sketch, curve} (a curve of another sketch, standing in for its extrusion along that sketch's normal): where they meet, as linked 3D curves. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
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
| [0.61.0](../../0.61.0/commands/sketch.intersection_curve.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.intersection_curve.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.intersection_curve.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.intersection_curve.md) | metadata changed | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.intersection_curve.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.intersection_curve.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.intersection_curve.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.intersection_curve.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.intersection_curve.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/sketch.intersection_curve.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/sketch.intersection_curve.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
