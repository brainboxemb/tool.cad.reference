{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.74.0",
  "title": "view.normal_to",
  "type": "reference",
  "url": "/solidcraft/0.74.0/commands/view.normal_to.html"
}

[Registry JSON](../../../../solidcraft/0.74.0/commands/view.normal_to.json) · [Exact engine.describe JSON](../../../../solidcraft/0.74.0/describe/view.normal_to.json)

## Input JSON Schema

Look along a straight model edge or normal to a planar edge, planar face, plane or finished sketch curve or profile. Uses the first supported selection. Targets the pick on model geometry, the centre for circular edges and arcs, the origin for planes and the centroid for profiles. Repeat to flip sides. Keeps the camera's distance, projection and up axis without editing the design or adding undo history.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` Camera `](#input-json-schema-type-camera) | No | The camera to turn. Default: the session's camera, or the home view when there is none. Its yaw and roll must also be within ±1e6 and its pitch within ±π/2. |  |


### Referenced types

#### Input JSON Schema type Camera

` object `

A camera orbiting a target point, as the view commands give it back. Angles are in radians, about the design frame in \`frame\` when there is one, else about the up axis.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number ` | Yes | From the target to the eye, in mm. | exclusiveMinimum: ` 0 ` |
| ` pitch ` | ` number ` | Yes | Elevation above the ground plane, from -π/2 (looking up) to π/2 (looking down). |  |
| ` target ` | ` array ` of (` number `) | Yes | The point the camera looks at, in mm: \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` yaw ` | ` number ` | Yes | Turn about the up axis; 0 looks along +Y, from the front. |  |
| ` fov ` | ` number ` | No | Vertical field of view; 0 is orthographic. Default: 0. | default: ` 0.0 `; minimum: ` 0 `; exclusiveMaximum: ` 3.141592653589793 ` |
| ` frame ` | ` object \| null ` | No | The design's own frame the angles are in (#6455): \{front, top\}, two principal world axes at right angles, or null for none (the up axis). Every camera the view commands and \`ui.camera\` give back has it, null for none. Given to a command that takes this camera: omitted or null is the up axis, and a frame that is not two principal axes at right angles reads as none. |  |
| ` roll ` | ` number ` | No | Turn about the viewing direction; 0 keeps the up axis upright. Default: 0. | default: ` 0.0 ` |
| ` up ` | ` enum ` | No | The world's up axis. Default: z. | default: ` "z" `; enum: ` ["z", "y"] ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "Camera": {
      "description": "A camera orbiting a target point, as the view commands give it back. Angles are in radians, about the design frame in `frame` when there is one, else about the up axis.",
      "properties": {
        "distance": {
          "description": "From the target to the eye, in mm.",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "fov": {
          "default": 0.0,
          "description": "Vertical field of view; 0 is orthographic. Default: 0.",
          "exclusiveMaximum": 3.141592653589793,
          "minimum": 0,
          "type": "number"
        },
        "frame": {
          "description": "The design's own frame the angles are in (#6455): {front, top}, two principal world axes at right angles, or null for none (the up axis). Every camera the view commands and `ui.camera` give back has it, null for none. Given to a command that takes this camera: omitted or null is the up axis, and a frame that is not two principal axes at right angles reads as none.",
          "type": [
            "object",
            "null"
          ]
        },
        "pitch": {
          "description": "Elevation above the ground plane, from -π/2 (looking up) to π/2 (looking down).",
          "type": "number"
        },
        "roll": {
          "default": 0.0,
          "description": "Turn about the viewing direction; 0 keeps the up axis upright. Default: 0.",
          "type": "number"
        },
        "target": {
          "description": "The point the camera looks at, in mm: [x, y, z].",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "up": {
          "default": "z",
          "description": "The world's up axis. Default: z.",
          "enum": [
            "z",
            "y"
          ]
        },
        "yaw": {
          "description": "Turn about the up axis; 0 looks along +Y, from the front.",
          "type": "number"
        }
      },
      "required": [
        "target",
        "yaw",
        "pitch",
        "distance"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Look along a straight model edge or normal to a planar edge, planar face, plane or\nfinished sketch curve or profile. Uses the first supported selection. Targets the\npick on model geometry, the centre for circular edges and arcs, the origin for\nplanes and the centroid for profiles. Repeat to flip sides. Keeps the camera's\ndistance, projection and up axis without editing the design or adding undo history.",
  "properties": {
    "camera": {
      "$ref": "#/$defs/Camera",
      "description": "The camera to turn. Default: the session's camera, or the home view when there is none.\nIts yaw and roll must also be within ±1e6 and its pitch within ±π/2."
    }
  },
  "title": "NormalToParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the standard views and \`view.normal\_to\` return: the camera after the turn, which the session keeps as its view.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` Camera `](#output-json-schema-type-camera) | Yes | The camera now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type Camera

` object `

A camera orbiting a target point, as the view commands give it back. Angles are in radians, about the design frame in \`frame\` when there is one, else about the up axis.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number ` | Yes | From the target to the eye, in mm. | exclusiveMinimum: ` 0 ` |
| ` pitch ` | ` number ` | Yes | Elevation above the ground plane, from -π/2 (looking up) to π/2 (looking down). |  |
| ` target ` | ` array ` of (` number `) | Yes | The point the camera looks at, in mm: \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` yaw ` | ` number ` | Yes | Turn about the up axis; 0 looks along +Y, from the front. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fov ` | ` number ` | No | Vertical field of view; 0 is orthographic. Default: 0. | default: ` 0.0 `; minimum: ` 0 `; exclusiveMaximum: ` 3.141592653589793 ` |
| ` frame ` | ` object \| null ` | No | The design's own frame the angles are in (#6455): \{front, top\}, two principal world axes at right angles, or null for none (the up axis). Every camera the view commands and \`ui.camera\` give back has it, null for none. Given to a command that takes this camera: omitted or null is the up axis, and a frame that is not two principal axes at right angles reads as none. |  |
| ` roll ` | ` number ` | No | Turn about the viewing direction; 0 keeps the up axis upright. Default: 0. | default: ` 0.0 ` |
| ` up ` | ` enum ` | No | The world's up axis. Default: z. | default: ` "z" `; enum: ` ["z", "y"] ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "Camera": {
      "description": "A camera orbiting a target point, as the view commands give it back. Angles are in radians, about the design frame in `frame` when there is one, else about the up axis.",
      "properties": {
        "distance": {
          "description": "From the target to the eye, in mm.",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fov": {
          "default": 0.0,
          "description": "Vertical field of view; 0 is orthographic. Default: 0.",
          "exclusiveMaximum": 3.141592653589793,
          "minimum": 0,
          "type": "number"
        },
        "frame": {
          "description": "The design's own frame the angles are in (#6455): {front, top}, two principal world axes at right angles, or null for none (the up axis). Every camera the view commands and `ui.camera` give back has it, null for none. Given to a command that takes this camera: omitted or null is the up axis, and a frame that is not two principal axes at right angles reads as none.",
          "type": [
            "object",
            "null"
          ]
        },
        "pitch": {
          "description": "Elevation above the ground plane, from -π/2 (looking up) to π/2 (looking down).",
          "type": "number"
        },
        "roll": {
          "default": 0.0,
          "description": "Turn about the viewing direction; 0 keeps the up axis upright. Default: 0.",
          "type": "number"
        },
        "target": {
          "description": "The point the camera looks at, in mm: [x, y, z].",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "up": {
          "default": "z",
          "description": "The world's up axis. Default: z.",
          "enum": [
            "z",
            "y"
          ]
        },
        "yaw": {
          "description": "Turn about the up axis; 0 looks along +Y, from the front.",
          "type": "number"
        }
      },
      "required": [
        "target",
        "yaw",
        "pitch",
        "distance"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What the standard views and `view.normal_to` return: the camera after the turn, which the\nsession keeps as its view.",
  "properties": {
    "camera": {
      "$ref": "#/$defs/Camera",
      "description": "The camera now."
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
    "camera"
  ],
  "title": "CameraReply",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
camera?: Camera (default: current session camera or home view) → camera; look along a straight edge or normal to a planar edge, flat face, cut face of a section, plane, finished sketch curve or profile; use the first supported pick and aim at the circle center for rims and arcs; repeat while aligned to flip the side; preserves scale and projection
```

```json
{
  "disabled_reason": "select a planar face, a cut face of a section, a plane, a straight or planar edge, or a finished sketch curve or profile",
  "enabled": false,
  "icon": "camera",
  "id": "view.normal_to",
  "label": "Normal to Selection",
  "panel": "",
  "params": "camera?: Camera (default: current session camera or home view) → camera; look along a straight edge or normal to a planar edge, flat face, cut face of a section, plane, finished sketch curve or profile; use the first supported pick and aim at the circle center for rims and arcs; repeat while aligned to flip the side; preserves scale and projection",
  "ribbon": [],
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
| 0.74.0 (current) | metadata changed | input: modified |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified, output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
