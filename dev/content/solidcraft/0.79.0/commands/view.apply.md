{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.apply",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.apply.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.apply.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.apply.json)

## Input JSON Schema

Move the viewport (and the MCP screenshot) to a standard view, a named view or a camera. View state only: not saved with the design and not an undo step. Give \`view\` or \`camera\`, not both. (A \`view\` that is not text is read as absent when a \`camera\` is given, as the handler does.)

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` ApplyCamera `](#input-json-schema-type-applycamera) | No | A camera to turn to. Not with \`view\`. |  |
| ` view ` | ` string \| null ` | No | A standard view: front, back, top, bottom, left, right, iso or home (the model framed from there), or a named view's name. Not with \`camera\`. | default: ` null ` |


### Referenced types

#### Input JSON Schema type ApplyCamera

` not specified ` \| ` not specified `

An orbit camera, in one of two forms. Angles: \`target\`, \`yaw\`, \`pitch\` and \`distance\`, in radians about the frame the camera is in (the design's own FRONT and TOP when it has them, else the up axis from the design settings). Or a point to look from: \`eye\` and \`target\` in world mm, with \`up\` or \`roll\`. Both take \`fov\`. Example: \{"eye": \[200, -200, 150\], "target": \[0, 0, 0\], "up": \[0, 0, 1\]\}; the same view as angles is \{"target": \[0, 0, 0\], "yaw": -0.785, "pitch": 0.488, "distance": 320.2\}.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` target ` | ` array ` of (` number `) | Yes | The point the camera looks at, in mm: \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` distance ` | ` number ` | No | From the target to the eye, in mm. Not with \`eye\`. | exclusiveMinimum: ` 0 ` |
| ` eye ` | ` not specified ` | No | The point the camera looks from, in world mm: \[x, y, z\]. Give it with \`target\` when using the point form. |  |
| ` fov ` | ` number ` | No | Vertical field of view in radians; 0 is orthographic. Default: 0. | default: ` 0.0 `; minimum: ` 0 ` |
| ` frame ` | ` object \| null ` | No | The design frame the angles are in, as \`ui.camera\` and the view commands always give it: \{front, top\}, two principal world axes at right angles, or null for none (the up axis); a camera given back is turned into the design's current frame and shows the view it was captured at. Omitted: the angles are in the design's current frame. Anything else is refused. Not with \`eye\`. |  |
| ` pitch ` | ` number ` | No | Elevation of the eye above the ground plane, in radians within ±π/2 (not degrees); π/2 is Top. Not with \`eye\`. | minimum: ` -1.5707963267948966 `; maximum: ` 1.5707963267948966 ` |
| ` roll ` | ` number ` | No | Turn about the viewing direction, clockwise, in radians; a finite number, clamped to ±π. Default: 0. | default: ` 0.0 ` |
| ` up ` | ` array ` of (` number `) | No | With \`eye\` only: a world direction the screen's up leans to, \[x, y, z\] (default \[0, 0, 1\], the same as \`roll\` 0). Not along the line of sight, and not with \`roll\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` yaw ` | ` number ` | No | Turn about the up axis, in radians; 0 looks along +Y (Front), π/2 along +X (Left), π (Back), -π/2 (Right). Not with \`eye\`. |  |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ApplyCamera": {
      "anyOf": [
        {
          "not": {
            "required": [
              "up"
            ]
          },
          "required": [
            "yaw",
            "pitch",
            "distance"
          ]
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "yaw"
                ]
              },
              {
                "required": [
                  "pitch"
                ]
              },
              {
                "required": [
                  "distance"
                ]
              },
              {
                "required": [
                  "frame"
                ]
              },
              {
                "required": [
                  "up",
                  "roll"
                ]
              }
            ]
          },
          "properties": {
            "eye": {
              "description": "The point the camera looks from, in world mm: [x, y, z]. Give it with `target` when using the point form.",
              "items": {
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "eye"
          ]
        }
      ],
      "description": "An orbit camera, in one of two forms. Angles: `target`, `yaw`, `pitch` and `distance`, in radians about the frame the camera is in (the design's own FRONT and TOP when it has them, else the up axis from the design settings). Or a point to look from: `eye` and `target` in world mm, with `up` or `roll`. Both take `fov`. Example: {\"eye\": [200, -200, 150], \"target\": [0, 0, 0], \"up\": [0, 0, 1]}; the same view as angles is {\"target\": [0, 0, 0], \"yaw\": -0.785, \"pitch\": 0.488, \"distance\": 320.2}.",
      "properties": {
        "distance": {
          "description": "From the target to the eye, in mm. Not with `eye`.",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "eye": {
          "description": "The point the camera looks from, in world mm: [x, y, z]. Give it with `target` when using the point form."
        },
        "fov": {
          "default": 0.0,
          "description": "Vertical field of view in radians; 0 is orthographic. Default: 0.",
          "minimum": 0,
          "type": "number"
        },
        "frame": {
          "description": "The design frame the angles are in, as `ui.camera` and the view commands always give it: {front, top}, two principal world axes at right angles, or null for none (the up axis); a camera given back is turned into the design's current frame and shows the view it was captured at. Omitted: the angles are in the design's current frame. Anything else is refused. Not with `eye`.",
          "type": [
            "object",
            "null"
          ]
        },
        "pitch": {
          "description": "Elevation of the eye above the ground plane, in radians within ±π/2 (not degrees); π/2 is Top. Not with `eye`.",
          "maximum": 1.5707963267948966,
          "minimum": -1.5707963267948966,
          "type": "number"
        },
        "roll": {
          "default": 0.0,
          "description": "Turn about the viewing direction, clockwise, in radians; a finite number, clamped to ±π. Default: 0.",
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
          "description": "With `eye` only: a world direction the screen's up leans to, [x, y, z] (default [0, 0, 1], the same as `roll` 0). Not along the line of sight, and not with `roll`.",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "yaw": {
          "description": "Turn about the up axis, in radians; 0 looks along +Y (Front), π/2 along +X (Left), π (Back), -π/2 (Right). Not with `eye`.",
          "type": "number"
        }
      },
      "required": [
        "target"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "view"
      ]
    },
    {
      "required": [
        "camera"
      ]
    }
  ],
  "description": "Move the viewport (and the MCP screenshot) to a standard view, a named view or a camera. View\nstate only: not saved with the design and not an undo step. Give `view` or `camera`, not both.\n(A `view` that is not text is read as absent when a `camera` is given, as the handler does.)",
  "not": {
    "required": [
      "view",
      "camera"
    ]
  },
  "properties": {
    "camera": {
      "$ref": "#/$defs/ApplyCamera",
      "description": "A camera to turn to. Not with `view`."
    },
    "view": {
      "default": null,
      "description": "A standard view: front, back, top, bottom, left, right, iso or home (the model framed\nfrom there), or a named view's name. Not with `camera`.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "ViewApplyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What the standard views return: the camera after the turn, which the session keeps as its view.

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
  "description": "What the standard views return: the camera after the turn, which the session keeps as its view.",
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
view?: front|back|top|bottom|left|right|iso|home (frames the model; these names come first, in any letter case, so a saved view of the same name is not reached) | a named view's name; or camera?: {target: [x,y,z], yaw, pitch, distance, fov?, roll?} (radians, mm, about the frame the camera is in: the design's own FRONT and TOP when it has them, else its up axis; yaw: heading of the line of sight, 0 along +Y (Front), π/2 along +X (Left), π (Back), −π/2 (Right); pitch: the eye's elevation, within ±π/2, π/2 = Top; roll defaults to 0, turns the picture clockwise, must be finite and is clamped to ±π; frame? is the design frame the angles are in, {front, top} or null for none (ui.camera and the view commands always give it, so a camera given back shows the view it was captured at; missing: the design's current frame; anything else is refused); the View angles readout shows these in degrees; up is refused here: the up axis comes from the design settings) | camera?: {eye: [x,y,z], target: [x,y,z], up?: [x,y,z], fov?, roll?} (world mm: looks from eye at target, the screen's up leaning to the world direction up, default +Z; not with yaw, pitch, distance or frame; the reply gives the angles) → camera. The viewport (and the MCP screenshot) moves there. View state: not saved, not an undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "camera",
  "id": "view.apply",
  "label": "Restore Named View",
  "panel": "",
  "params": "view?: front|back|top|bottom|left|right|iso|home (frames the model; these names come first, in any letter case, so a saved view of the same name is not reached) | a named view's name; or camera?: {target: [x,y,z], yaw, pitch, distance, fov?, roll?} (radians, mm, about the frame the camera is in: the design's own FRONT and TOP when it has them, else its up axis; yaw: heading of the line of sight, 0 along +Y (Front), π/2 along +X (Left), π (Back), −π/2 (Right); pitch: the eye's elevation, within ±π/2, π/2 = Top; roll defaults to 0, turns the picture clockwise, must be finite and is clamped to ±π; frame? is the design frame the angles are in, {front, top} or null for none (ui.camera and the view commands always give it, so a camera given back shows the view it was captured at; missing: the design's current frame; anything else is refused); the View angles readout shows these in degrees; up is refused here: the up axis comes from the design settings) | camera?: {eye: [x,y,z], target: [x,y,z], up?: [x,y,z], fov?, roll?} (world mm: looks from eye at target, the screen's up leaning to the world direction up, default +Z; not with yaw, pitch, distance or frame; the reply gives the angles) → camera. The viewport (and the MCP screenshot) moves there. View state: not saved, not an undo step",
  "ribbon": [
    {
      "group": "Views",
      "in_menu": false,
      "label": "Restore View",
      "tab": "View"
    }
  ],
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
| 0.75.0 | unchanged | output: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified, output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
