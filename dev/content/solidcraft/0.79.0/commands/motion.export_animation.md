{
  "referenceBackend": "solidcraft",
  "referenceCategory": "motion",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "motion.export_animation",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/motion.export_animation.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/motion.export_animation.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/motion.export_animation.json)

## Input JSON Schema

Draw a motion as an animation, frame by frame with the headless renderer: a motion study played (\`study\`), one joint driven from \`from\` to \`to\` (\`joint\`), an exploded view coming apart (\`view\`, and back together with \`back\`), or a camera path (\`camera\_keys\`). Written as an animated GIF, an APNG, or a folder of PNG frames. The design is not changed, nor its placements.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` path ` | ` string ` | Yes | A .gif or .apng file, or a folder for the PNG frames (frame-0001.png, frame-0002.png, …), made where missing; frames of an earlier export there are removed first. Not one .png file. At most 4096 bytes (the schema counts characters), with no control characters. | minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |
| ` axes ` | ` boolean ` | No | Draw the origin's axes. Default: true. | default: ` true ` |
| ` back ` | ` boolean ` | No | With \`view\`: true comes back together too, exploded at the middle frame of an odd count. Default: false. | default: ` false ` |
| ` background ` | ` enum ` \| ` array ` of (` integer `) \| ` object ` | No | Frame backdrop: \`"light"\` (default), \`"dark"\`, \`"transparent"\` (PNG folder or \`.apng\` only), \`\[r, g, b\]\` solid colour (0…255), or \`\{top, bottom, middle?\}\` gradient. |  |
| ` camera ` | ` object ` | No | The base camera the frames are drawn from: fields of ui.camera's reply. Fields left out keep the default view: view.apply's camera, or the home view framing the model (for an exploded view, both assembled and exploded). Angles in radians. |  |
| ` camera_keys ` | ` array ` of (` object `) | No | Keyframed camera track across the clip (2…1000 keyframes with strictly increasing \`at\` in 0…1). Can animate alone or alongside \`study\`, \`joint\`, or \`view\`. \`yaw\` is interpolated without wrapping mod 2π so full turntable orbits work cleanly. Omitted camera fields fall back to the resolved base camera. | minItems: ` 2 `; maxItems: ` 1000 ` |
| ` fps ` | ` number ` | No | A GIF or APNG's frames per second, 1…50. Both count in hundredths of a second, so the reply's \`fps\` is the rate it plays at. Default: 20. | default: ` 20 `; minimum: ` 1 `; maximum: ` 50 ` |
| ` from ` | ` not specified ` | No | With \`joint\`: the value the motion starts at, a number (degrees for an angle, mm for a distance, between -1e9 and 1e9) or an expression such as "width / 2" or "30 deg". Not read without a joint. |  |
| ` grid ` | ` boolean ` | No | Draw the ground grid. Default: true. | default: ` true ` |
| ` grid_base_mm ` | ` number ` | No | The grid ladder's spacing at level 0, in millimetres. Default: 1. A positive finite number. | default: ` 1 `; exclusiveMinimum: ` 0 ` |
| ` grid_factor ` | ` integer ` | No | How many minor spaces make the next coarser grid line, 2…10000. Default: 10. | default: ` 10 `; minimum: ` 2 `; maximum: ` 10000 ` |
| ` height ` | ` number ` | No | The frames' height in pixels, 16…4096 (rounded). Default: 500. | default: ` 500 `; minimum: ` 16 `; maximum: ` 4096 ` |
| ` index ` | ` not specified ` | No | With \`joint\`: which of its values to drive, below its value count. Default: 0. Not read without a joint. |  |
| ` joint ` | ` number \| string ` | No | A joint, by id (a number) or name, driven from \`from\` to \`to\`; a rigid joint doesn't move. Instead of \`view\` or \`study\`. |  |
| ` samples ` | ` number ` | No | How many frames, 2…1000, with at most 2^30 pixels in all for explicit GIF \`samples\` and PNG frames (omitted \`samples\` on a GIF keeps the 2^26-pixel default cap: 4 at 4096 × 4096). Default: the study's steps + 1, 100 for a joint, 41 for an exploded view (81 with \`back\`), or 61 for camera-only. | minimum: ` 2 `; maximum: ` 1000 ` |
| ` study ` | ` number \| string ` | No | A motion study, by id (a number) or name, played from start to end. A number is looked up as an id first, text as a name first. Instead of \`view\` or \`joint\`. |  |
| ` to ` | ` not specified ` | No | With \`joint\`: the value the motion ends at, a number (degrees for an angle, mm for a distance, between -1e9 and 1e9) or an expression such as "width / 2" or "30 deg". Not read without a joint. |  |
| ` view ` | ` number \| string ` | No | An exploded view, by id (a number) or name: the parts coming apart from where they are assembled. Instead of \`study\` or \`joint\`. |  |
| ` width ` | ` number ` | No | The frames' width in pixels, 16…4096 (rounded). Default: 800. | default: ` 800 `; minimum: ` 16 `; maximum: ` 4096 ` |


### Structure: ` background `

- ` anyOf 1 ` — ` enum `: enum: ` ["light", "dark", "transparent"] `
- ` anyOf 2 ` — ` array ` of (` integer `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 255 `
- ` anyOf 3 ` — ` object `
    - ` bottom ` — ` array ` of (` integer `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 255 `
    - ` middle ` — ` array ` of (` integer `): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 255 `
    - ` top ` — ` array ` of (` integer `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` integer `: minimum: ` 0 `; maximum: ` 255 `

### Structure: ` camera `

- ` distance ` — ` number `: From the target to the eye, in mm. maximum: ` 1000000000000000.0 `; exclusiveMinimum: ` 0 `
- ` fov ` — ` number `: Vertical field of view; 0 is orthographic. minimum: ` 0 `; exclusiveMaximum: ` 3 `
- ` pitch ` — ` number `: Elevation of the eye above the ground plane. minimum: ` -1.5707963267948966 `; maximum: ` 1.5707963267948966 `
- ` roll ` — ` number `: Turn about the viewing direction.
- ` target ` — ` array ` of (` number `): The point looked at, \[x, y, z\] in mm. minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` up ` — ` enum `: The world's up axis. enum: ` ["z", "y"] `
- ` yaw ` — ` number `: Turn about the up axis; 0 looks along +Y, from the front.

### Structure: ` camera_keys `

- ` Array item ` — ` object `
    - ` at ` — ` number ` (required in this object): Normalized position in the clip, 0…1, strictly increasing across keyframes. minimum: ` 0 `; maximum: ` 1 `
    - ` distance ` — ` number `: From the target to the eye, in mm. maximum: ` 1000000000000000.0 `; exclusiveMinimum: ` 0 `
    - ` easing ` — ` enum `: Easing curve across the segment starting at this keyframe. Default: \`linear\`. default: ` "linear" `; enum: ` ["linear", "ease_in", "ease_out", "ease_in_out", "step"] `
    - ` fov ` — ` number `: Vertical field of view; 0 is orthographic. minimum: ` 0 `; exclusiveMaximum: ` 3 `
    - ` pitch ` — ` number `: Elevation of the eye above the ground plane. minimum: ` -1.5707963267948966 `; maximum: ` 1.5707963267948966 `
    - ` roll ` — ` number `: Turn about the viewing direction.
    - ` target ` — ` array ` of (` number `): The point looked at, \[x, y, z\] in mm. minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `
    - ` up ` — ` enum `: The world's up axis. enum: ` ["z", "y"] `
    - ` yaw ` — ` number `: Turn about the up axis; 0 looks along +Y, from the front.

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "not": {
        "required": [
          "joint"
        ]
      }
    },
    {
      "properties": {
        "from": {
          "type": [
            "number",
            "string"
          ]
        },
        "index": {
          "default": 0,
          "minimum": 0,
          "type": "integer"
        },
        "to": {
          "type": [
            "number",
            "string"
          ]
        }
      }
    }
  ],
  "dependentRequired": {
    "back": [
      "view"
    ],
    "joint": [
      "from",
      "to"
    ]
  },
  "description": "Draw a motion as an animation, frame by frame with the headless renderer: a motion study played (`study`), one joint driven from `from` to `to` (`joint`), an exploded view coming apart (`view`, and back together with `back`), or a camera path (`camera_keys`). Written as an animated GIF, an APNG, or a folder of PNG frames. The design is not changed, nor its placements.",
  "oneOf": [
    {
      "required": [
        "view"
      ]
    },
    {
      "required": [
        "study"
      ]
    },
    {
      "required": [
        "joint"
      ]
    },
    {
      "allOf": [
        {
          "required": [
            "camera_keys"
          ]
        },
        {
          "not": {
            "required": [
              "view"
            ]
          }
        },
        {
          "not": {
            "required": [
              "study"
            ]
          }
        },
        {
          "not": {
            "required": [
              "joint"
            ]
          }
        }
      ]
    }
  ],
  "properties": {
    "axes": {
      "default": true,
      "description": "Draw the origin's axes. Default: true.",
      "type": "boolean"
    },
    "back": {
      "default": false,
      "description": "With `view`: true comes back together too, exploded at the middle frame of an odd count. Default: false.",
      "type": "boolean"
    },
    "background": {
      "anyOf": [
        {
          "enum": [
            "light",
            "dark",
            "transparent"
          ]
        },
        {
          "items": {
            "maximum": 255,
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "additionalProperties": false,
          "properties": {
            "bottom": {
              "items": {
                "maximum": 255,
                "minimum": 0,
                "type": "integer"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "middle": {
              "items": {
                "maximum": 255,
                "minimum": 0,
                "type": "integer"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "top": {
              "items": {
                "maximum": 255,
                "minimum": 0,
                "type": "integer"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            }
          },
          "required": [
            "top",
            "bottom"
          ],
          "type": "object"
        }
      ],
      "description": "Frame backdrop: `\"light\"` (default), `\"dark\"`, `\"transparent\"` (PNG folder or `.apng` only), `[r, g, b]` solid colour (0…255), or `{top, bottom, middle?}` gradient."
    },
    "camera": {
      "additionalProperties": false,
      "description": "The base camera the frames are drawn from: fields of ui.camera's reply. Fields left out keep the default view: view.apply's camera, or the home view framing the model (for an exploded view, both assembled and exploded). Angles in radians.",
      "properties": {
        "distance": {
          "description": "From the target to the eye, in mm.",
          "exclusiveMinimum": 0,
          "maximum": 1000000000000000.0,
          "type": "number"
        },
        "fov": {
          "description": "Vertical field of view; 0 is orthographic.",
          "exclusiveMaximum": 3,
          "minimum": 0,
          "type": "number"
        },
        "pitch": {
          "description": "Elevation of the eye above the ground plane.",
          "maximum": 1.5707963267948966,
          "minimum": -1.5707963267948966,
          "type": "number"
        },
        "roll": {
          "description": "Turn about the viewing direction.",
          "type": "number"
        },
        "target": {
          "description": "The point looked at, [x, y, z] in mm.",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "up": {
          "description": "The world's up axis.",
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
      "type": "object"
    },
    "camera_keys": {
      "description": "Keyframed camera track across the clip (2…1000 keyframes with strictly increasing `at` in 0…1). Can animate alone or alongside `study`, `joint`, or `view`. `yaw` is interpolated without wrapping mod 2π so full turntable orbits work cleanly. Omitted camera fields fall back to the resolved base camera.",
      "items": {
        "additionalProperties": false,
        "properties": {
          "at": {
            "description": "Normalized position in the clip, 0…1, strictly increasing across keyframes.",
            "maximum": 1,
            "minimum": 0,
            "type": "number"
          },
          "distance": {
            "description": "From the target to the eye, in mm.",
            "exclusiveMinimum": 0,
            "maximum": 1000000000000000.0,
            "type": "number"
          },
          "easing": {
            "default": "linear",
            "description": "Easing curve across the segment starting at this keyframe. Default: `linear`.",
            "enum": [
              "linear",
              "ease_in",
              "ease_out",
              "ease_in_out",
              "step"
            ]
          },
          "fov": {
            "description": "Vertical field of view; 0 is orthographic.",
            "exclusiveMaximum": 3,
            "minimum": 0,
            "type": "number"
          },
          "pitch": {
            "description": "Elevation of the eye above the ground plane.",
            "maximum": 1.5707963267948966,
            "minimum": -1.5707963267948966,
            "type": "number"
          },
          "roll": {
            "description": "Turn about the viewing direction.",
            "type": "number"
          },
          "target": {
            "description": "The point looked at, [x, y, z] in mm.",
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "up": {
            "description": "The world's up axis.",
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
          "at"
        ],
        "type": "object"
      },
      "maxItems": 1000,
      "minItems": 2,
      "type": "array"
    },
    "fps": {
      "default": 20,
      "description": "A GIF or APNG's frames per second, 1…50. Both count in hundredths of a second, so the reply's `fps` is the rate it plays at. Default: 20.",
      "maximum": 50,
      "minimum": 1,
      "type": "number"
    },
    "from": {
      "description": "With `joint`: the value the motion starts at, a number (degrees for an angle, mm for a distance, between -1e9 and 1e9) or an expression such as \"width / 2\" or \"30 deg\". Not read without a joint."
    },
    "grid": {
      "default": true,
      "description": "Draw the ground grid. Default: true.",
      "type": "boolean"
    },
    "grid_base_mm": {
      "default": 1,
      "description": "The grid ladder's spacing at level 0, in millimetres. Default: 1. A positive finite number.",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "grid_factor": {
      "default": 10,
      "description": "How many minor spaces make the next coarser grid line, 2…10000. Default: 10.",
      "maximum": 10000,
      "minimum": 2,
      "type": "integer"
    },
    "height": {
      "default": 500,
      "description": "The frames' height in pixels, 16…4096 (rounded). Default: 500.",
      "maximum": 4096,
      "minimum": 16,
      "type": "number"
    },
    "index": {
      "description": "With `joint`: which of its values to drive, below its value count. Default: 0. Not read without a joint."
    },
    "joint": {
      "description": "A joint, by id (a number) or name, driven from `from` to `to`; a rigid joint doesn't move. Instead of `view` or `study`.",
      "type": [
        "number",
        "string"
      ]
    },
    "path": {
      "description": "A .gif or .apng file, or a folder for the PNG frames (frame-0001.png, frame-0002.png, …), made where missing; frames of an earlier export there are removed first. Not one .png file. At most 4096 bytes (the schema counts characters), with no control characters.",
      "maxLength": 4096,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    },
    "samples": {
      "description": "How many frames, 2…1000, with at most 2^30 pixels in all for explicit GIF `samples` and PNG frames (omitted `samples` on a GIF keeps the 2^26-pixel default cap: 4 at 4096 × 4096). Default: the study's steps + 1, 100 for a joint, 41 for an exploded view (81 with `back`), or 61 for camera-only.",
      "maximum": 1000,
      "minimum": 2,
      "type": "number"
    },
    "study": {
      "description": "A motion study, by id (a number) or name, played from start to end. A number is looked up as an id first, text as a name first. Instead of `view` or `joint`.",
      "type": [
        "number",
        "string"
      ]
    },
    "to": {
      "description": "With `joint`: the value the motion ends at, a number (degrees for an angle, mm for a distance, between -1e9 and 1e9) or an expression such as \"width / 2\" or \"30 deg\". Not read without a joint."
    },
    "view": {
      "description": "An exploded view, by id (a number) or name: the parts coming apart from where they are assembled. Instead of `study` or `joint`.",
      "type": [
        "number",
        "string"
      ]
    },
    "width": {
      "default": 800,
      "description": "The frames' width in pixels, 16…4096 (rounded). Default: 800.",
      "maximum": 4096,
      "minimum": 16,
      "type": "number"
    }
  },
  "required": [
    "path"
  ],
  "title": "ExportAnimationParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`motion.export\_animation\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | The bytes written: the GIF or APNG's, or all the PNG frames'. | minimum: ` 0 `; format: ` "uint" ` |
| ` format ` | ` string ` | Yes | \`gif\` for an animated GIF, \`apng\` for an animated PNG, \`png\` for a folder of PNG frames. |  |
| ` frames ` | ` integer ` | Yes | How many frames were drawn. | minimum: ` 0 `; format: ` "uint" ` |
| ` height ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint32" ` |
| ` path ` | ` string ` | Yes | The file or the folder written, as given. |  |
| ` renderer ` | ` string ` | Yes | What drew the frames: \`cpu\` for the CPU rasterizer. |  |
| ` stopped_at ` | ` integer \| null ` | Yes | The sample it stopped at, or \`null\` when it played to the end. | minimum: ` 0 `; format: ` "uint" ` |
| ` stopped_by_contact ` | ` object \| null ` | Yes | Where two parts in a contact set touched and stopped the motion, or \`null\`. |  |
| ` stopped_by_loop ` | ` object \| null ` | Yes | The joint whose closed loop could no longer close (\`\{joint\}\`), or \`null\`. |  |
| ` width ` | ` integer ` | Yes | The frame size, in pixels. | minimum: ` 0 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` fps ` | ` number \| null ` | No | A GIF or APNG's frames per second: the rate it plays at, in hundredths of a second. Absent for a folder of PNG frames. | format: ` "double" ` |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` unmoved ` | ` array ` of ([` UnmovedJoint `](#output-json-schema-type-unmovedjoint)) | No | The driven joints that can move nothing, each with why, as \`motion.play\` names them: the frames show them standing still. |  |
| ` warning ` | ` string \| null ` | No | What frames drawn by the CPU rasterizer lack. Absent otherwise. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` unmoved `

- ` Array item ` — [` UnmovedJoint `](#output-json-schema-type-unmovedjoint)

### Referenced types

#### Output JSON Schema type UnmovedJoint

` object `

A keyed joint that can move nothing, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string \| null ` | Yes | Its name, or \`null\` when the joint is gone. |  |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "UnmovedJoint": {
      "description": "A keyed joint that can move nothing, and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name, or `null` when the joint is gone.",
          "type": [
            "string",
            "null"
          ]
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "reason"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `motion.export_animation` returns.",
  "properties": {
    "bytes": {
      "description": "The bytes written: the GIF or APNG's, or all the PNG frames'.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "description": "`gif` for an animated GIF, `apng` for an animated PNG, `png` for a folder of PNG frames.",
      "type": "string"
    },
    "fps": {
      "description": "A GIF or APNG's frames per second: the rate it plays at, in hundredths of a second. Absent\nfor a folder of PNG frames.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "frames": {
      "description": "How many frames were drawn.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "height": {
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "path": {
      "description": "The file or the folder written, as given.",
      "type": "string"
    },
    "renderer": {
      "description": "What drew the frames: `cpu` for the CPU rasterizer.",
      "type": "string"
    },
    "stopped_at": {
      "description": "The sample it stopped at, or `null` when it played to the end.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "stopped_by_contact": {
      "additionalProperties": true,
      "description": "Where two parts in a contact set touched and stopped the motion, or `null`.",
      "type": [
        "object",
        "null"
      ]
    },
    "stopped_by_loop": {
      "additionalProperties": true,
      "description": "The joint whose closed loop could no longer close (`{joint}`), or `null`.",
      "type": [
        "object",
        "null"
      ]
    },
    "unmoved": {
      "description": "The driven joints that can move nothing, each with why, as `motion.play` names them: the\nframes show them standing still.",
      "items": {
        "$ref": "#/$defs/UnmovedJoint"
      },
      "type": "array"
    },
    "warning": {
      "description": "What frames drawn by the CPU rasterizer lack. Absent otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "width": {
      "description": "The frame size, in pixels.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "path",
    "format",
    "frames",
    "width",
    "height",
    "bytes",
    "renderer",
    "stopped_at",
    "stopped_by_loop",
    "stopped_by_contact"
  ],
  "title": "AnimationExported",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
study: id|name, or joint: id|name with from and to (degrees for angles, mm for distances, or expressions) and index?, or view: id|name (an exploded view, coming apart from the assembled placement) with back? (default false; true: back together too, exploded at the middle frame of an odd count); path: a .gif file, or a folder for PNG frames (frame-0001.png, frame-0002.png, …); samples? (frames, 2…1000; default the study's steps + 1, 100 for a joint, 41 for a view or 81 with back); width?, height? (16…4096 pixels, default 800 × 500); camera?: {target, yaw, pitch, roll?, distance, fov?, up?} (ui.camera's reply; fields left out keep the default view: view.apply's camera, or the home view framing the model, for a view both assembled and exploded); fps? (1…50, default 20); grid?, axes? (default true: the ground grid and the origin's axes) - draws the study as it plays, the joint as it is driven or the view as it explodes, with the headless renderer → path, format, frames, width, height, fps (GIF), bytes, renderer, unmoved?: [{joint, name, reason}] (driven joints that can move nothing, so the frames stand still), stopped_at, stopped_by_loop, stopped_by_contact (the design is not changed, nor its placements)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "export",
  "id": "motion.export_animation",
  "label": "Export Motion Animation",
  "panel": "",
  "params": "study: id|name, or joint: id|name with from and to (degrees for angles, mm for distances, or expressions) and index?, or view: id|name (an exploded view, coming apart from the assembled placement) with back? (default false; true: back together too, exploded at the middle frame of an odd count); path: a .gif file, or a folder for PNG frames (frame-0001.png, frame-0002.png, …); samples? (frames, 2…1000; default the study's steps + 1, 100 for a joint, 41 for a view or 81 with back); width?, height? (16…4096 pixels, default 800 × 500); camera?: {target, yaw, pitch, roll?, distance, fov?, up?} (ui.camera's reply; fields left out keep the default view: view.apply's camera, or the home view framing the model, for a view both assembled and exploded); fps? (1…50, default 20); grid?, axes? (default true: the ground grid and the origin's axes) - draws the study as it plays, the joint as it is driven or the view as it explodes, with the headless renderer → path, format, frames, width, height, fps (GIF), bytes, renderer, unmoved?: [{joint, name, reason}] (driven joints that can move nothing, so the frames stand still), stopped_at, stopped_by_loop, stopped_by_contact (the design is not changed, nor its placements)",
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
| 0.74.0 | metadata changed | output: modified |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | input: modified, output: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
