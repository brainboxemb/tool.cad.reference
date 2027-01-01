{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "render.camera.get",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/render.camera.get.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/render.camera.get.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/render.camera.get.json)

## Input JSON Schema

The camera set in the view, if any. No parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "The camera set in the view, if any. No parameters.",
  "title": "GetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.camera.get\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` RenderCamera `](#output-json-schema-type-rendercamera) \| ` null ` | Yes | The camera set in the view, or \`null\` when none is. |  |
| ` document_changed ` | ` boolean ` | Yes | Always false: the design doesn't change. |  |
| ` explicit_view ` | ` boolean ` | Yes | Whether a camera is set in the view. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` camera `

- ` anyOf 1 ` — [` RenderCamera `](#output-json-schema-type-rendercamera)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type RenderCamera

` object `

A render camera orbiting a target point. Lengths are in mm and angles in radians, about the design frame in \`frame\` when there is one, else about the up axis.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number ` | Yes | From the target to the eye, in mm. With fov: 0, the visible height is 0.8 times distance; mm per pixel is that height divided by the image height in pixels. | exclusiveMinimum: ` 0 ` |
| ` fov ` | ` number ` | Yes | Vertical field of view in radians; 0 is orthographic, with visible height 0.8 times distance. | minimum: ` 0 `; exclusiveMaximum: ` 3.141592653589793 ` |
| ` pitch ` | ` number ` | Yes | Elevation above the ground plane: π/2 looks straight down. |  |
| ` target ` | ` array ` of (` number `) | Yes | The point the camera looks at, in mm: \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` yaw ` | ` number ` | Yes | Turn about the up axis; 0 looks along +Y, from the front. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` frame ` | ` object \| null ` | No | The design's own frame the angles are in (#6455): \{front, top\}, two principal world axes at right angles, or null for none (the up axis). A render camera is kept as given, not turned into the design's frame, so omitted is null, as in render setups saved before frames. Every camera given back has it. A given camera with a bad \`frame\` is refused. |  |
| ` roll ` | ` number ` | No | Turn about the viewing direction; 0 keeps the up axis upright. Default: 0. | default: ` 0.0 ` |
| ` up ` | ` enum ` | No | The world's up axis. Default: z. | default: ` "z" `; enum: ` ["z", "y"] ` |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "RenderCamera": {
      "additionalProperties": false,
      "description": "A render camera orbiting a target point. Lengths are in mm and angles in radians, about the design frame in `frame` when there is one, else about the up axis.",
      "properties": {
        "distance": {
          "description": "From the target to the eye, in mm. With fov: 0, the visible height is 0.8 times distance; mm per pixel is that height divided by the image height in pixels.",
          "exclusiveMinimum": 0,
          "type": "number"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "fov": {
          "description": "Vertical field of view in radians; 0 is orthographic, with visible height 0.8 times distance.",
          "exclusiveMaximum": 3.141592653589793,
          "minimum": 0,
          "type": "number"
        },
        "frame": {
          "description": "The design's own frame the angles are in (#6455): {front, top}, two principal world axes at right angles, or null for none (the up axis). A render camera is kept as given, not turned into the design's frame, so omitted is null, as in render setups saved before frames. Every camera given back has it. A given camera with a bad `frame` is refused.",
          "type": [
            "object",
            "null"
          ]
        },
        "pitch": {
          "description": "Elevation above the ground plane: π/2 looks straight down.",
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
        "distance",
        "fov"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.camera.get` returns.",
  "properties": {
    "camera": {
      "anyOf": [
        {
          "$ref": "#/$defs/RenderCamera"
        },
        {
          "type": "null"
        }
      ],
      "description": "The camera set in the view, or `null` when none is."
    },
    "document_changed": {
      "description": "Always false: the design doesn't change.",
      "type": "boolean"
    },
    "explicit_view": {
      "description": "Whether a camera is set in the view.",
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
    "camera",
    "explicit_view",
    "document_changed"
  ],
  "title": "CameraInfo",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
No parameters. Returns the explicitly defined current view camera, or null if the session has no camera override. No camera is fitted, no job is started and no saved setup or engineering document is changed.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "camera",
  "id": "render.camera.get",
  "label": "Inspect Render Camera",
  "panel": "",
  "params": "No parameters. Returns the explicitly defined current view camera, or null if the session has no camera override. No camera is fitted, no job is started and no saved setup or engineering document is changed.",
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
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | output: modified |
| 0.52.0 | unchanged | output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
