{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "view.navigate",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/view.navigate.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/view.navigate.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/view.navigate.json)

## Input JSON Schema

\`view.navigate\`: turn, pan, orbit or zoom a camera without changing the design or adding to undo. \`camera\` is always needed, and then one of three: \`direction\` (look from it), \`action\` (a turn, a roll, home or fit) or \`motion\` (direct manipulation, which wins when given and does not take \`fit\`). Keys of the other forms are not used.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` Camera `](#input-json-schema-type-camera) | Yes | The camera to move, as \`ui.inspect\` gives it. Its yaw and roll must also be within ±1e6 and its pitch within ±π/2. |  |
| ` action ` | [` NavigateAction `](#input-json-schema-type-navigateaction) | No | A turn without \`direction\`: left, right, up or down turn the view \`degrees\`, clockwise and counterclockwise roll it a quarter turn, level rolls it back to zero, home shows the isometric view framed, fit frames the model. Turn Around turns half a turn about screen up. |  |
| ` anchor ` | ` array ` of (` number `) \| ` object ` | No | Zoom towards this point (mm). Default: the camera's target. |  |
| ` degrees ` | ` number ` | No | How far left, right, up or down turn the view, above 0 and at most 180. Default: 90. | maximum: ` 180 `; exclusiveMinimum: ` 0 ` |
| ` delta ` | ` array ` of (` number `) \| ` object ` | No | Pan or orbit by this many pixels. |  |
| ` direction ` | ` array ` of (` number `) \| ` object ` | No | Look from this direction, in the camera's up-axis frame: a finite nonzero vector of length at most 2. |  |
| ` factor ` | ` number ` | No | The zoom factor, 0.05 to 20. | minimum: ` 0.05 `; maximum: ` 20.0 `; format: ` "double" ` |
| ` fit ` | ` boolean ` | No | Also frame the whole model from the new direction, as home does. Not with \`motion\`. Default: false. |  |
| ` free_orbit ` | ` boolean ` | No | Orbit through the poles. Default: false. |  |
| ` motion ` | [` NavigateMotion `](#input-json-schema-type-navigatemotion) | No | Direct manipulation: pan and orbit need \`delta\`, pan and an orbit about a \`pivot\` need \`viewport\`, zoom needs \`factor\`. |  |
| ` pivot ` | ` array ` of (` number `) \| ` object ` | No | Orbit about this point (mm) rather than the camera's target. |  |
| ` viewport ` | ` array ` of (` number `) \| ` object ` | No | The viewport's size in pixels, for a pan or an orbit about a pivot. |  |


### Structure: ` anchor `

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Structure: ` delta `

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: minimum: ` -10000.0 `; maximum: ` 10000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): minimum: ` -10000.0 `; maximum: ` 10000.0 `
    - ` y ` — ` number ` (required in this object): minimum: ` -10000.0 `; maximum: ` 10000.0 `

### Structure: ` direction `

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Structure: ` pivot `

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

### Structure: ` viewport `

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `: minimum: ` 1.0 `; maximum: ` 1000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): minimum: ` 1.0 `; maximum: ` 1000000.0 `
    - ` y ` — ` number ` (required in this object): minimum: ` 1.0 `; maximum: ` 1000000.0 `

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


#### Input JSON Schema type NavigateAction

` string ` \| ` "turn_around" ` \| ` "level" ` \| ` "home" ` \| ` "fit" `

What a navigation turns the camera by.

- ` oneOf 1 ` — ` string `: enum: ` ["left", "right", "up", "down", "clockwise", "counterclockwise"] `
- ` oneOf 2 ` — ` "turn_around" `: Turn half a turn about the screen's vertical axis, retaining screen up.
- ` oneOf 3 ` — ` "level" `: Roll back to zero, keeping where the camera looks.
- ` oneOf 4 ` — ` "home" `: The isometric view, framed on the whole model.
- ` oneOf 5 ` — ` "fit" `: Frame the whole model.

#### Input JSON Schema type NavigateMotion

` string `

A direct manipulation of the camera. enum: ` ["pan", "orbit", "zoom"] `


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
    },
    "NavigateAction": {
      "description": "What a navigation turns the camera by.",
      "oneOf": [
        {
          "enum": [
            "left",
            "right",
            "up",
            "down",
            "clockwise",
            "counterclockwise"
          ],
          "type": "string"
        },
        {
          "const": "turn_around",
          "description": "Turn half a turn about the screen's vertical axis, retaining screen up.",
          "type": "string"
        },
        {
          "const": "level",
          "description": "Roll back to zero, keeping where the camera looks.",
          "type": "string"
        },
        {
          "const": "home",
          "description": "The isometric view, framed on the whole model.",
          "type": "string"
        },
        {
          "const": "fit",
          "description": "Frame the whole model.",
          "type": "string"
        }
      ]
    },
    "NavigateMotion": {
      "description": "A direct manipulation of the camera.",
      "enum": [
        "pan",
        "orbit",
        "zoom"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.navigate`: turn, pan, orbit or zoom a camera without changing the design or adding to\nundo. `camera` is always needed, and then one of three: `direction` (look from it), `action`\n(a turn, a roll, home or fit) or `motion` (direct manipulation, which wins when given and\ndoes not take `fit`). Keys of the other forms are not used.",
  "properties": {
    "action": {
      "$ref": "#/$defs/NavigateAction",
      "description": "A turn without `direction`: left, right, up or down turn the view `degrees`, clockwise and\ncounterclockwise roll it a quarter turn, level rolls it back to zero, home shows the\nisometric view framed, fit frames the model. Turn Around turns half a turn about screen up."
    },
    "anchor": {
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
      "description": "Zoom towards this point (mm). Default: the camera's target."
    },
    "camera": {
      "$ref": "#/$defs/Camera",
      "description": "The camera to move, as `ui.inspect` gives it. Its yaw and roll must also be within ±1e6\nand its pitch within ±π/2."
    },
    "degrees": {
      "description": "How far left, right, up or down turn the view, above 0 and at most 180. Default: 90.",
      "exclusiveMinimum": 0,
      "maximum": 180,
      "type": "number"
    },
    "delta": {
      "anyOf": [
        {
          "items": {
            "maximum": 10000.0,
            "minimum": -10000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "maximum": 10000.0,
              "minimum": -10000.0,
              "type": "number"
            },
            "y": {
              "maximum": 10000.0,
              "minimum": -10000.0,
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
      "description": "Pan or orbit by this many pixels."
    },
    "direction": {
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
      "description": "Look from this direction, in the camera's up-axis frame: a finite nonzero vector of\nlength at most 2."
    },
    "factor": {
      "description": "The zoom factor, 0.05 to 20.",
      "format": "double",
      "maximum": 20.0,
      "minimum": 0.05,
      "type": "number"
    },
    "fit": {
      "description": "Also frame the whole model from the new direction, as home does. Not with `motion`.\nDefault: false.",
      "type": "boolean"
    },
    "free_orbit": {
      "description": "Orbit through the poles. Default: false.",
      "type": "boolean"
    },
    "motion": {
      "$ref": "#/$defs/NavigateMotion",
      "description": "Direct manipulation: pan and orbit need `delta`, pan and an orbit about a `pivot` need\n`viewport`, zoom needs `factor`."
    },
    "pivot": {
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
      "description": "Orbit about this point (mm) rather than the camera's target."
    },
    "viewport": {
      "anyOf": [
        {
          "items": {
            "maximum": 1000000.0,
            "minimum": 1.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "maximum": 1000000.0,
              "minimum": 1.0,
              "type": "number"
            },
            "y": {
              "maximum": 1000000.0,
              "minimum": 1.0,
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
      "description": "The viewport's size in pixels, for a pan or an orbit about a pivot."
    }
  },
  "required": [
    "camera"
  ],
  "title": "NavigateParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.navigate\` returns: the camera after the move, and whether the window should also frame the whole model. The window applies both; the design is not changed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` Camera `](#output-json-schema-type-camera) | Yes | The camera now. |  |
| ` fit ` | ` boolean ` | Yes | Frame the whole model from the new direction. |  |
| ` continuous ` | ` boolean \| null ` | No | True for a \`motion\`; absent for a turn. |  |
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
  "description": "What `view.navigate` returns: the camera after the move, and whether the window should also\nframe the whole model. The window applies both; the design is not changed.",
  "properties": {
    "camera": {
      "$ref": "#/$defs/Camera",
      "description": "The camera now."
    },
    "continuous": {
      "description": "True for a `motion`; absent for a turn.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "fit": {
      "description": "Frame the whole model from the new direction.",
      "type": "boolean"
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
    "camera",
    "fit"
  ],
  "title": "NavigateResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
camera: Camera; direction?: [x,y,z] in the camera's up-axis frame; or action: left|right|up|down|clockwise|counterclockwise|turn_around|level|home|fit, degrees?: 0..180 (how far left|right|up|down|clockwise|counterclockwise turn; default 90), fit?: bool (frame the whole model from the new direction as well, as home does; default false); or motion: pan|orbit|zoom, delta?: [dx,dy] (pixels, each ±10000), free_orbit?: bool (orbit through poles, default false), viewport?: [width,height] (1..1000000, required for pan or pivot), pivot?: [x,y,z] (also keeps a pivot fixed across direction or turn actions), factor?: 0.05..20 (required for zoom), anchor?: [x,y,z] → camera, fit, continuous?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "orbit",
  "id": "view.navigate",
  "label": "Navigate View",
  "panel": "",
  "params": "camera: Camera; direction?: [x,y,z] in the camera's up-axis frame; or action: left|right|up|down|clockwise|counterclockwise|turn_around|level|home|fit, degrees?: 0..180 (how far left|right|up|down|clockwise|counterclockwise turn; default 90), fit?: bool (frame the whole model from the new direction as well, as home does; default false); or motion: pan|orbit|zoom, delta?: [dx,dy] (pixels, each ±10000), free_orbit?: bool (orbit through poles, default false), viewport?: [width,height] (1..1000000, required for pan or pivot), pivot?: [x,y,z] (also keeps a pivot fixed across direction or turn actions), factor?: 0.05..20 (required for zoom), anchor?: [x,y,z] → camera, fit, continuous?",
  "ribbon": [
    {
      "group": "Views",
      "in_menu": true,
      "label": "Navigate View",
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
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | metadata changed | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified, output: modified |
| 0.50.0 | metadata changed | input: modified |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
