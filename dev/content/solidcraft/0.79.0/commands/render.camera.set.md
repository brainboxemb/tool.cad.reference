{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "render.camera.set",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/render.camera.set.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/render.camera.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/render.camera.set.json)

## Input JSON Schema

Set the camera in the view from a complete camera snapshot. Nothing in the design changes, and there is no undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` RenderCamera `](#input-json-schema-type-rendercamera) | Yes | The camera: \`target\`, \`yaw\`, \`pitch\`, \`distance\` and \`fov\`, and optionally \`roll\`, \`up\` and \`frame\`. |  |


### Referenced types

#### Input JSON Schema type RenderCamera

` object `

A render camera orbiting a target point. Lengths are in mm and angles in radians, about the design frame in \`frame\` when there is one, else about the up axis. Lengths are at most 1e9 mm in size, and angles at most 1e6 radians.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` distance ` | ` number ` | Yes | From the target to the eye, in mm. With fov: 0, the visible height is 0.8 times distance; mm per pixel is that height divided by the image height in pixels. | maximum: ` 1000000000.0 `; exclusiveMinimum: ` 0 ` |
| ` fov ` | ` number ` | Yes | Vertical field of view in radians; 0 is orthographic, with visible height 0.8 times distance. | minimum: ` 0 `; exclusiveMaximum: ` 3.141592653589793 ` |
| ` pitch ` | ` number ` | Yes | Elevation above the ground plane: π/2 looks straight down. | minimum: ` -1000000.0 `; maximum: ` 1000000.0 ` |
| ` target ` | ` array ` of (` number `) | Yes | The point the camera looks at, in mm: \[x, y, z\]. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` yaw ` | ` number ` | Yes | Turn about the up axis; 0 looks along +Y, from the front. | minimum: ` -1000000.0 `; maximum: ` 1000000.0 ` |
| ` frame ` | ` object \| null ` | No | The design's own frame the angles are in (#6455): \{front, top\}, two principal world axes at right angles, or null for none (the up axis). A render camera is kept as given, not turned into the design's frame, so omitted is null, as in render setups saved before frames. Every camera given back has it. A given camera with a bad \`frame\` is refused. |  |
| ` roll ` | ` number ` | No | Turn about the viewing direction; 0 keeps the up axis upright. Default: 0. | default: ` 0.0 `; minimum: ` -1000000.0 `; maximum: ` 1000000.0 ` |
| ` up ` | ` enum ` | No | The world's up axis. Default: z. | default: ` "z" `; enum: ` ["z", "y"] ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
    "RenderCamera": {
      "additionalProperties": false,
      "description": "A render camera orbiting a target point. Lengths are in mm and angles in radians, about the design frame in `frame` when there is one, else about the up axis. Lengths are at most 1e9 mm in size, and angles at most 1e6 radians.",
      "properties": {
        "distance": {
          "description": "From the target to the eye, in mm. With fov: 0, the visible height is 0.8 times distance; mm per pixel is that height divided by the image height in pixels.",
          "exclusiveMinimum": 0,
          "maximum": 1000000000.0,
          "type": "number"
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
          "maximum": 1000000.0,
          "minimum": -1000000.0,
          "type": "number"
        },
        "roll": {
          "default": 0.0,
          "description": "Turn about the viewing direction; 0 keeps the up axis upright. Default: 0.",
          "maximum": 1000000.0,
          "minimum": -1000000.0,
          "type": "number"
        },
        "target": {
          "description": "The point the camera looks at, in mm: [x, y, z].",
          "items": {
            "maximum": 1000000000.0,
            "minimum": -1000000000.0,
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
          "maximum": 1000000.0,
          "minimum": -1000000.0,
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
  "additionalProperties": false,
  "description": "Set the camera in the view from a complete camera snapshot. Nothing in the design changes,\nand there is no undo step.",
  "properties": {
    "camera": {
      "$ref": "#/$defs/RenderCamera",
      "description": "The camera: `target`, `yaw`, `pitch`, `distance` and `fov`, and optionally `roll`, `up`\nand `frame`."
    }
  },
  "required": [
    "camera"
  ],
  "title": "SetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.camera.set\` returns: the camera now in the view.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` RenderCamera `](#output-json-schema-type-rendercamera) | Yes |  |  |
| ` document_changed ` | ` boolean ` | Yes | Always false: the design doesn't change. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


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
  "description": "What `render.camera.set` returns: the camera now in the view.",
  "properties": {
    "camera": {
      "$ref": "#/$defs/RenderCamera"
    },
    "document_changed": {
      "description": "Always false: the design doesn't change.",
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
    "document_changed"
  ],
  "title": "CameraSet",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
camera: complete Render Camera snapshot (target, yaw, pitch, distance, fov; roll defaults to 0 and up to z). Validates the same finite mm/radian bounds as saved render intent, preserves explicit roll/up and changes only transient view state. No model evaluation, setup save, renderer, dirty flag or undo step. Design view.apply retains its separate up-axis policy.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "camera",
  "id": "render.camera.set",
  "label": "Set Render Camera",
  "panel": "",
  "params": "camera: complete Render Camera snapshot (target, yaw, pitch, distance, fov; roll defaults to 0 and up to z). Validates the same finite mm/radian bounds as saved render intent, preserves explicit roll/up and changes only transient view state. No model evaluation, setup save, renderer, dirty flag or undo step. Design view.apply retains its separate up-axis policy.",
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
| 0.53.0 | unchanged | input: modified, output: modified |
| 0.52.0 | unchanged | input: modified, output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
