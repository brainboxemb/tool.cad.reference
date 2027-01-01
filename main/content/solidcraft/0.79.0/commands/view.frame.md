{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.frame",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.frame.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.frame.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.frame.json)

## Input JSON Schema

Give the design its own FRONT and TOP, or go back to the up axis preference. The principal axis nearest the view becomes the face that is set; the other face stays where it was when it is at right angles to it, else it becomes the axis nearest the screen's up. The standard views, Home and the orbit follow the design's frame; geometry doesn't move. Saved with the design; one undo step. The viewport turns to the face that was set (Home after a reset). Give \`set\` or \`reset: true\`, not both.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` ViewCamera `](#input-json-schema-type-viewcamera) | No | The current view, as \`ui.camera\` and the view commands give it. Required with \`set\`. With \`reset\`, the viewport keeps its projection; without one, it starts from Home. |  |
| ` reset ` | ` boolean \| null ` | No | true: the design drops its own frame and follows the up axis preference again. Default: false. | default: ` null ` |
| ` set ` | [` FrameFace `](#input-json-schema-type-frameface) \| ` null ` | No | The face the view becomes: front or top. Needs \`camera\`. Refused while the view is midway between two principal axes. |  |


### Structure: ` set `

- ` anyOf 1 ` — [` FrameFace `](#input-json-schema-type-frameface)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FrameFace

` string `

The face to set: front or top. enum: ` ["front", "top"] `


#### Input JSON Schema type ViewCamera

` object `

An orbit camera. Angles are in radians, about the frame the camera is in: the design's own FRONT and TOP when it has them, else its up axis.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number ` | Yes | From the target to the eye, in mm. | exclusiveMinimum: ` 0 ` |
| ` pitch ` | ` number ` | Yes | Elevation of the eye above the ground plane. |  |
| ` target ` | ` array ` of (` number `) | Yes | The point the camera looks at, in mm: \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` yaw ` | ` number ` | Yes | Turn about the up axis; 0 looks along +Y, from the front. |  |
| ` fov ` | ` number ` | No | Vertical field of view; 0 is orthographic. Default: 0. | default: ` 0.0 ` |
| ` frame ` | ` object \| null ` | No | The design frame the angles are in, as \`ui.camera\` and the view commands always give it: \{front, top\}, two principal world axes at right angles, or null for none (the up axis); a camera given back is turned into the design's current frame and shows the view it was captured at. Omitted: the angles are in the design's current frame. Anything else is refused. |  |
| ` roll ` | ` number ` | No | Rotation about the view direction, in radians. Default: 0. | default: ` 0.0 ` |
| ` up ` | ` string ` | No | The world axis pointing up. Default: z. | default: ` "z" `; enum: ` ["z", "y"] ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FrameFace": {
      "description": "The face to set: front or top.",
      "enum": [
        "front",
        "top"
      ],
      "type": "string"
    },
    "ViewCamera": {
      "description": "An orbit camera. Angles are in radians, about the frame the camera is in: the design's own FRONT and TOP when it has them, else its up axis.",
      "properties": {
        "distance": {
          "description": "From the target to the eye, in mm.",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "fov": {
          "default": 0.0,
          "description": "Vertical field of view; 0 is orthographic. Default: 0.",
          "type": "number"
        },
        "frame": {
          "description": "The design frame the angles are in, as `ui.camera` and the view commands always give it: {front, top}, two principal world axes at right angles, or null for none (the up axis); a camera given back is turned into the design's current frame and shows the view it was captured at. Omitted: the angles are in the design's current frame. Anything else is refused.",
          "type": [
            "object",
            "null"
          ]
        },
        "pitch": {
          "description": "Elevation of the eye above the ground plane.",
          "type": "number"
        },
        "roll": {
          "default": 0.0,
          "description": "Rotation about the view direction, in radians. Default: 0.",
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
          "description": "The world axis pointing up. Default: z.",
          "enum": [
            "z",
            "y"
          ],
          "type": "string"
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
  "description": "Give the design its own FRONT and TOP, or go back to the up axis preference. The principal\naxis nearest the view becomes the face that is set; the other face stays where it was when it\nis at right angles to it, else it becomes the axis nearest the screen's up. The standard views,\nHome and the orbit follow the design's frame; geometry doesn't move. Saved with the design; one\nundo step. The viewport turns to the face that was set (Home after a reset). Give `set` or\n`reset: true`, not both.",
  "properties": {
    "camera": {
      "$ref": "#/$defs/ViewCamera",
      "description": "The current view, as `ui.camera` and the view commands give it. Required with `set`. With\n`reset`, the viewport keeps its projection; without one, it starts from Home."
    },
    "reset": {
      "default": null,
      "description": "true: the design drops its own frame and follows the up axis preference again. Default:\nfalse.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "set": {
      "anyOf": [
        {
          "$ref": "#/$defs/FrameFace"
        },
        {
          "type": "null"
        }
      ],
      "description": "The face the view becomes: front or top. Needs `camera`. Refused while the view is midway\nbetween two principal axes."
    }
  },
  "title": "ViewFrameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.frame\` returns: the design's frame now, and the camera the viewport turned to.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

This schema is composed with ` anyOf `. Each object variant is shown separately; the exact JSON Schema below remains authoritative.

### anyOf variant 1

After \`set\`: the design's own frame.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` Camera `](#output-json-schema-type-camera) | Yes | The camera now, looking at the face that was set. |  |
| ` front ` | ` array ` of (` number `) | Yes | Out of the FRONT face, a world axis: \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` top ` | ` array ` of (` number `) | Yes | Out of the TOP face, a world axis: \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### anyOf variant 2

After \`reset\`: no frame of its own.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` Camera `](#output-json-schema-type-camera) | Yes | The camera now, at Home. |  |
| ` frame ` | ` null ` | Yes | Always null: the design follows the up axis preference. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |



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
  "anyOf": [
    {
      "description": "After `set`: the design's own frame.",
      "properties": {
        "camera": {
          "$ref": "#/$defs/Camera",
          "description": "The camera now, looking at the face that was set."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "front": {
          "description": "Out of the FRONT face, a world axis: [x, y, z].",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "top": {
          "description": "Out of the TOP face, a world axis: [x, y, z].",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "front",
        "top",
        "camera"
      ],
      "type": "object"
    },
    {
      "description": "After `reset`: no frame of its own.",
      "properties": {
        "camera": {
          "$ref": "#/$defs/Camera",
          "description": "The camera now, at Home."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "frame": {
          "description": "Always null: the design follows the up axis preference.",
          "type": "null"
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
        "frame",
        "camera"
      ],
      "type": "object"
    }
  ],
  "description": "What `view.frame` returns: the design's frame now, and the camera the viewport turned to.",
  "title": "ViewFrameResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
set?: front|top (the principal axis nearest `camera`'s view becomes that face; the other keeps its place when it can), camera: {target, yaw, pitch, distance, fov?, roll?, up?, frame?} (the view, as ui.camera and the view commands give it); or reset?: true (back to the up axis preference). The design's standard views, Home and the orbit follow its FRONT and TOP; geometry doesn't move. Saved with the design, an undo step; the viewport turns to the face that was set → front, top (world axes) or null
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "camera",
  "id": "view.frame",
  "label": "Set View Orientation",
  "panel": "",
  "params": "set?: front|top (the principal axis nearest `camera`'s view becomes that face; the other keeps its place when it can), camera: {target, yaw, pitch, distance, fov?, roll?, up?, frame?} (the view, as ui.camera and the view commands give it); or reset?: true (back to the up axis preference). The design's standard views, Home and the orbit follow its FRONT and TOP; geometry doesn't move. Saved with the design, an undo step; the viewport turns to the face that was set → front, top (world axes) or null",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
