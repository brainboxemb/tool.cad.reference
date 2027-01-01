{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "sketch.helix",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/sketch.helix.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/sketch.helix.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/sketch.helix.json)

## Input JSON Schema

Add a helix wound on a cylindrical or conical face to the active sketch, as a linked 3D curve that follows the face. It starts at an angle or a point and ends at an angle or a point; it is given its turns, its pitch or both; it winds clockwise or counter-clockwise. The turns are a target: the helix makes the nearest number of turns that ends at the end angle (the reply gives the turns and pitch made). One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` face ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | Yes | A point \[x, y, z\] in mm on the face: it picks the face (the body's face nearest it), which must be a cylinder or a cone. |  |
| ` body ` | ` string \| null ` | No | The face's body, by name. Default: the body nearest the \`face\` point. | default: ` null ` |
| ` direction ` | [` HelixDirectionParam `](#input-json-schema-type-helixdirectionparam) \| ` null ` | No | Which way it winds. Default: clockwise. | default: ` null ` |
| ` end ` | [` HelixEndParam `](#input-json-schema-type-helixendparam) \| ` null ` | No | Where the helix ends. Default: angle 0. |  |
| ` input ` | [` HelixInputParam `](#input-json-schema-type-helixinputparam) \| ` null ` | No | Which of \`turns\` and \`pitch\` are given. Default: turns. | default: ` null ` |
| ` link ` | ` string \| null ` | No | The id of a helix's link in the active sketch: change that helix to these values (one undo step; the link and its 3D curve keep their ids) instead of adding one. | default: ` null ` |
| ` pitch ` | ` number \| null ` | No | The pitch in mm per turn (more than 0), with input pitch or turns\_and\_pitch. | default: ` null `; exclusiveMinimum: ` 0.0 `; format: ` "double" ` |
| ` start ` | [` HelixEndParam `](#input-json-schema-type-helixendparam) \| ` null ` | No | Where the helix starts. Default: angle 0. |  |
| ` turns ` | ` number \| null ` | No | The turns (more than 0, at most 124), with input turns or turns\_and\_pitch. | default: ` null `; exclusiveMinimum: ` 0.0 `; format: ` "double" ` |


### Structure: ` direction `

- ` anyOf 1 ` — [` HelixDirectionParam `](#input-json-schema-type-helixdirectionparam)
- ` anyOf 2 ` — ` null `

### Structure: ` end `

- ` anyOf 1 ` — [` HelixEndParam `](#input-json-schema-type-helixendparam)
- ` anyOf 2 ` — ` null `

### Structure: ` face `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` null `

### Structure: ` input `

- ` anyOf 1 ` — [` HelixInputParam `](#input-json-schema-type-helixinputparam)
- ` anyOf 2 ` — ` null `

### Structure: ` start `

- ` anyOf 1 ` — [` HelixEndParam `](#input-json-schema-type-helixendparam)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type HelixDirectionParam

` "clockwise" ` \| ` "counterclockwise" `

Which way the helix winds, seen from its start looking along the face's axis toward its end.

- ` oneOf 1 ` — ` "clockwise" `: Clockwise: a right-hand helix.
- ` oneOf 2 ` — ` "counterclockwise" `: Counter-clockwise: a left-hand helix.

#### Input JSON Schema type HelixEndParam

` object `

Where the helix starts or ends: exactly one of \`angle\` and \`point\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` angle ` | ` number \| null ` | No | An angle in degrees about the face's axis, from the world axis X, Y or Z least aligned with it. A start at an angle is on the face's end along the axis; an end at an angle is where the turns or the pitch put it. | default: ` null `; format: ` "double" ` |
| ` point ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No | A point \[x, y, z\] in mm on the face: its angle about the axis and its height along it. |  |


#### Input JSON Schema type HelixInputParam

` "turns" ` \| ` "pitch" ` \| ` "turns_and_pitch" `

What the helix is given besides where it starts and ends.

- ` oneOf 1 ` — ` "turns" `: The turns (\`turns\`): the helix runs the face's height, or to the end point; the pitch follows.
- ` oneOf 2 ` — ` "pitch" `: The pitch (\`pitch\`): the helix runs the face's height, or to the end point; the turns follow.
- ` oneOf 3 ` — ` "turns_and_pitch" `: Both (\`turns\` and \`pitch\`): the height is their product. The end must be an angle.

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
    "HelixDirectionParam": {
      "description": "Which way the helix winds, seen from its start looking along the face's axis toward its end.",
      "oneOf": [
        {
          "const": "clockwise",
          "description": "Clockwise: a right-hand helix.",
          "type": "string"
        },
        {
          "const": "counterclockwise",
          "description": "Counter-clockwise: a left-hand helix.",
          "type": "string"
        }
      ]
    },
    "HelixEndParam": {
      "additionalProperties": false,
      "description": "Where the helix starts or ends: exactly one of `angle` and `point`.",
      "properties": {
        "angle": {
          "default": null,
          "description": "An angle in degrees about the face's axis, from the world axis X, Y or Z least aligned\nwith it. A start at an angle is on the face's end along the axis; an end at an angle is\nwhere the turns or the pitch put it.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "point": {
          "anyOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "type": "null"
            }
          ],
          "description": "A point [x, y, z] in mm on the face: its angle about the axis and its height along it."
        }
      },
      "type": "object"
    },
    "HelixInputParam": {
      "description": "What the helix is given besides where it starts and ends.",
      "oneOf": [
        {
          "const": "turns",
          "description": "The turns (`turns`): the helix runs the face's height, or to the end point; the pitch follows.",
          "type": "string"
        },
        {
          "const": "pitch",
          "description": "The pitch (`pitch`): the helix runs the face's height, or to the end point; the turns follow.",
          "type": "string"
        },
        {
          "const": "turns_and_pitch",
          "description": "Both (`turns` and `pitch`): the height is their product. The end must be an angle.",
          "type": "string"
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
  "description": "Add a helix wound on a cylindrical or conical face to the active sketch, as a linked 3D curve\nthat follows the face. It starts at an angle or a point and ends at an angle or a point; it is\ngiven its turns, its pitch or both; it winds clockwise or counter-clockwise. The turns are a\ntarget: the helix makes the nearest number of turns that ends at the end angle (the reply\ngives the turns and pitch made). One undo step.",
  "properties": {
    "body": {
      "default": null,
      "description": "The face's body, by name. Default: the body nearest the `face` point.",
      "type": [
        "string",
        "null"
      ]
    },
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/HelixDirectionParam"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Which way it winds. Default: clockwise."
    },
    "end": {
      "anyOf": [
        {
          "$ref": "#/$defs/HelixEndParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where the helix ends. Default: angle 0."
    },
    "face": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point [x, y, z] in mm on the face: it picks the face (the body's face nearest it), which\nmust be a cylinder or a cone."
    },
    "input": {
      "anyOf": [
        {
          "$ref": "#/$defs/HelixInputParam"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "Which of `turns` and `pitch` are given. Default: turns."
    },
    "link": {
      "default": null,
      "description": "The id of a helix's link in the active sketch: change that helix to these values (one undo\nstep; the link and its 3D curve keep their ids) instead of adding one.",
      "type": [
        "string",
        "null"
      ]
    },
    "pitch": {
      "default": null,
      "description": "The pitch in mm per turn (more than 0), with input pitch or turns_and_pitch.",
      "exclusiveMinimum": 0.0,
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "start": {
      "anyOf": [
        {
          "$ref": "#/$defs/HelixEndParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where the helix starts. Default: angle 0."
    },
    "turns": {
      "default": null,
      "description": "The turns (more than 0, at most 124), with input turns or turns_and_pitch.",
      "exclusiveMinimum": 0.0,
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "face"
  ],
  "title": "HelixParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.helix\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` array ` of (` string `) | Yes | The ids of the curves it made. |  |
| ` end ` | ` array ` of (` number `) | Yes | Where it ends, \[x, y, z\] in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` height ` | ` number ` | Yes | Its rise along the face's axis, in mm. | format: ` "double" ` |
| ` link ` | ` string ` | Yes | The link's id (\`j1\`). |  |
| ` pitch ` | ` number ` | Yes | The pitch it makes, in mm per turn. | format: ` "double" ` |
| ` points ` | ` array ` of (` string `) | Yes | The ids of the points it made. |  |
| ` start ` | ` array ` of (` number `) | Yes | Where it starts, \[x, y, z\] in mm. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` turns ` | ` number ` | Yes | The turns the helix makes. | format: ` "double" ` |
| ` wires ` | ` array ` of (` string `) | Yes | The ids of the wires it made. |  |
| ` created ` | ` not specified ` | No | What the command added to the sketch, as every sketch command reports it (the engine adds it): \`\{points, curves, constraints, dimensions\}\`, and \`wires\` when there are any. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` curves `

- ` Array item ` — ` string `

### Structure: ` end `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` points `

- ` Array item ` — ` string `

### Structure: ` start `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` wires `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.helix` returns.",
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
    "end": {
      "description": "Where it ends, [x, y, z] in mm.",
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
    "height": {
      "description": "Its rise along the face's axis, in mm.",
      "format": "double",
      "type": "number"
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
    "pitch": {
      "description": "The pitch it makes, in mm per turn.",
      "format": "double",
      "type": "number"
    },
    "points": {
      "description": "The ids of the points it made.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "start": {
      "description": "Where it starts, [x, y, z] in mm.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "turns": {
      "description": "The turns the helix makes.",
      "format": "double",
      "type": "number"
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
    "wires",
    "turns",
    "pitch",
    "height",
    "start",
    "end"
  ],
  "title": "HelixResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
face: [x,y,z] (a point on a cylindrical or conical face), body? (default: the body nearest the point); input?: turns|pitch|turns_and_pitch (default turns); turns?: number (> 0, at most 124; with turns and turns_and_pitch); pitch?: mm per turn (> 0; with pitch and turns_and_pitch); start?: {angle: degrees} | {point: [x,y,z]} (default {angle: 0}; angles are about the face's axis from the world axis X, Y or Z least aligned with it; a start at an angle is on the face's end along the axis); end?: {angle} | {point} (default {angle: 0}; turns_and_pitch needs an angle); direction?: clockwise|counterclockwise (default clockwise, seen from the start looking along the axis toward the end: a right-hand helix); link?: id (a helix's link in the active sketch: change it to these values, keeping its ids). The turns are a target: the helix makes the nearest number of turns that ends at the end angle. With turns the helix runs the face's height (or to the end point); with pitch, to the end point, or the most turns of that pitch that stay on the face (refused when not even the fewest that end at the end angle do). Needs an active sketch: a linked 3D curve that follows the face; the reply gives the turns, pitch, height, start and end made. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "helix",
  "id": "sketch.helix",
  "label": "Helix",
  "panel": "CREATE",
  "params": "face: [x,y,z] (a point on a cylindrical or conical face), body? (default: the body nearest the point); input?: turns|pitch|turns_and_pitch (default turns); turns?: number (> 0, at most 124; with turns and turns_and_pitch); pitch?: mm per turn (> 0; with pitch and turns_and_pitch); start?: {angle: degrees} | {point: [x,y,z]} (default {angle: 0}; angles are about the face's axis from the world axis X, Y or Z least aligned with it; a start at an angle is on the face's end along the axis); end?: {angle} | {point} (default {angle: 0}; turns_and_pitch needs an angle); direction?: clockwise|counterclockwise (default clockwise, seen from the start looking along the axis toward the end: a right-hand helix); link?: id (a helix's link in the active sketch: change it to these values, keeping its ids). The turns are a target: the helix makes the nearest number of turns that ends at the end angle. With turns the helix runs the face's height (or to the end point); with pitch, to the end point, or the most turns of that pitch that stay on the face (refused when not even the fewest that end at the end angle do). Needs an active sketch: a linked 3D curve that follows the face; the reply gives the turns, pitch, height, start and end made. Returns created: {points, curves, constraints, dimensions}: the ids of what it added (stable and never reused: usable right away in sketch.dimension, sketch.constraint.*, sketch.delete…)",
  "ribbon": [
    {
      "group": "Create",
      "in_menu": true,
      "label": "Helix",
      "tab": "Sketch"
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
