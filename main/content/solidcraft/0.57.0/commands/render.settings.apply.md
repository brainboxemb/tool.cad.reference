{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.settings.apply",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.settings.apply.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.settings.apply.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.settings.apply.json)

## Input JSON Schema

Put a saved render setup's camera, with its roll and up axis, in the view. Nothing in the design changes, and there is no undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The saved render setup, by name: trimmed, at most 128 bytes, with no control characters. | minLength: ` 1 `; maxLength: ` 128 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Put a saved render setup's camera, with its roll and up axis, in the view. Nothing in the\ndesign changes, and there is no undo step.",
  "properties": {
    "name": {
      "description": "The saved render setup, by name: trimmed, at most 128 bytes, with no control characters.",
      "maxLength": 128,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "title": "ApplyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.settings.apply\` returns: the setup and its camera, now in the view.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` camera ` | [` RenderCamera `](#output-json-schema-type-rendercamera) | Yes |  |  |
| ` name ` | ` string ` | Yes |  |  |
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
| ` frame ` | ` object \| null ` | No | The design's own frame the angles are in (#6455): \{front, top\}, two world axes at right angles. Omitted or null: the up axis. A frame that is not two principal axes at right angles reads as none. |  |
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
          "description": "The design's own frame the angles are in (#6455): {front, top}, two world axes at right angles. Omitted or null: the up axis. A frame that is not two principal axes at right angles reads as none.",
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
  "description": "What `render.settings.apply` returns: the setup and its camera, now in the view.",
  "properties": {
    "camera": {
      "$ref": "#/$defs/RenderCamera"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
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
    "name",
    "camera"
  ],
  "title": "CameraApplied",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name: saved setup. Applies its existing Camera snapshot including roll/up as view state, without modifying the document or starting a render.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "camera",
  "id": "render.settings.apply",
  "label": "Apply Render Camera",
  "panel": "",
  "params": "name: saved setup. Applies its existing Camera snapshot including roll/up as view state, without modifying the document or starting a render.",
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
| [0.61.0](../../0.61.0/commands/render.settings.apply.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.settings.apply.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.settings.apply.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.settings.apply.md) | unchanged | output: modified |
| [0.52.0](../../0.52.0/commands/render.settings.apply.md) | unchanged | output: modified |
| [0.50.0](../../0.50.0/commands/render.settings.apply.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.settings.apply.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.settings.apply.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.settings.apply.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.settings.apply.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.settings.apply.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
