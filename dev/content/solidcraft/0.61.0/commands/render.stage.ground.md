{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.stage.ground",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.stage.ground.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.stage.ground.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.stage.ground.json)

## Input JSON Schema

Fit one ground panel under the visible product, a little below its lowest point, and save it with a render setup in one undo step. The setup must render with the CPU raytracer or the GPU path tracer. The product's clearance from the panel is checked again on every render.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The render setup, saved or new. |  |
| ` gap_mm ` | ` number ` | No | The gap between the product's lowest point and the ground (mm): 0.0001 to 1000. Default: 0.1. | default: ` 0.1 `; minimum: ` 0.0001 `; maximum: ` 1000.0 `; format: ` "double" ` |
| ` margin_fraction ` | ` number ` | No | How far the ground reaches past the product on each side, as a share of the product's largest size: 0 to 10. Default: 0.25. | default: ` 0.25 `; minimum: ` 0.0 `; maximum: ` 10.0 `; format: ` "double" ` |
| ` reflectance_linear ` | ` array ` of (` number `) | No | How much light the ground reflects, as linear red, green and blue: each 0 to 1. Default: 0.18 each. | default: ` [0.18, 0.18, 0.18] `; minItems: ` 3 `; maxItems: ` 3 ` |
| ` replace_stage ` | ` boolean ` | No | Replace a stage the setup already has. Without it, such a setup is refused. | default: ` false ` |
| ` set ` | ` object ` | No | Changes to the setup before the ground is fitted, as \`render.settings.set\` takes them: an object of at most 13 setup fields. Default: none. | default: ` {} ` |


### Structure: ` reflectance_linear `

- ` Array item ` — ` number `: format: ` "double" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Fit one ground panel under the visible product, a little below its lowest point, and save\nit with a render setup in one undo step. The setup must render with the CPU raytracer or the\nGPU path tracer. The product's clearance from the panel is checked again on every render.",
  "properties": {
    "gap_mm": {
      "default": 0.1,
      "description": "The gap between the product's lowest point and the ground (mm): 0.0001 to 1000.\nDefault: 0.1.",
      "format": "double",
      "maximum": 1000.0,
      "minimum": 0.0001,
      "type": "number"
    },
    "margin_fraction": {
      "default": 0.25,
      "description": "How far the ground reaches past the product on each side, as a share of the product's\nlargest size: 0 to 10. Default: 0.25.",
      "format": "double",
      "maximum": 10.0,
      "minimum": 0.0,
      "type": "number"
    },
    "name": {
      "description": "The render setup, saved or new.",
      "type": "string"
    },
    "reflectance_linear": {
      "default": [
        0.18,
        0.18,
        0.18
      ],
      "description": "How much light the ground reflects, as linear red, green and blue: each 0 to 1.\nDefault: 0.18 each.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "replace_stage": {
      "default": false,
      "description": "Replace a stage the setup already has. Without it, such a setup is refused.",
      "type": "boolean"
    },
    "set": {
      "default": {},
      "description": "Changes to the setup before the ground is fitted, as `render.settings.set` takes them:\nan object of at most 13 setup fields. Default: none.",
      "maxProperties": 13,
      "type": "object"
    }
  },
  "required": [
    "name"
  ],
  "title": "GroundParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.stage.ground\`, \`render.stage.backdrop\` and \`render.stage.clear\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` clearance ` | ` string ` | Yes | How the product's clearance from the panels is checked. |  |
| ` engineering_geometry_unchanged ` | ` boolean ` | Yes | Always true: the design's bodies don't change. |  |
| ` name ` | ` string ` | Yes | The render setup. |  |
| ` setup ` | ` not specified ` | Yes | The setup as saved, as the render settings commands give it. |  |
| ` stage_only ` | ` boolean ` | Yes | Always true: the panels exist only in renders. |  |
| ` camera_preserved ` | ` boolean \| null ` | No | A backdrop: always true, the setup's camera stays as it is. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` geometry_kind ` | ` string \| null ` | No | A backdrop's shape: \`finite\_floor\_and\_wall\` or \`24\_segment\_polygonal\_cyclorama\`. |  |
| ` light_transport ` | ` string \| null ` | No | A backdrop's part in the lighting. |  |
| ` limitations ` | ` array \| null ` | No | A backdrop's limits, in sentences. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` limitations `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.stage.ground`, `render.stage.backdrop` and `render.stage.clear` return.",
  "properties": {
    "camera_preserved": {
      "description": "A backdrop: always true, the setup's camera stays as it is.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "clearance": {
      "description": "How the product's clearance from the panels is checked.",
      "type": "string"
    },
    "engineering_geometry_unchanged": {
      "description": "Always true: the design's bodies don't change.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "geometry_kind": {
      "description": "A backdrop's shape: `finite_floor_and_wall` or `24_segment_polygonal_cyclorama`.",
      "type": [
        "string",
        "null"
      ]
    },
    "light_transport": {
      "description": "A backdrop's part in the lighting.",
      "type": [
        "string",
        "null"
      ]
    },
    "limitations": {
      "description": "A backdrop's limits, in sentences.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "name": {
      "description": "The render setup.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "setup": {
      "description": "The setup as saved, as the render settings commands give it."
    },
    "stage_only": {
      "description": "Always true: the panels exist only in renders.",
      "type": "boolean"
    }
  },
  "required": [
    "name",
    "setup",
    "engineering_geometry_unchanged",
    "stage_only",
    "clearance"
  ],
  "title": "StageSaved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name: typed raytrace setup, set?: setup patch, margin_fraction?:0.25, gap_mm?:0.1, reflectance_linear?:[0.18,0.18,0.18], replace_stage?:false. Fits one finite passive ground below the visible product once and saves its physical transforms in one undo. Product AABB separation is rechecked on every render.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_scene",
  "id": "render.stage.ground",
  "label": "Save Render Ground",
  "panel": "",
  "params": "name: typed raytrace setup, set?: setup patch, margin_fraction?:0.25, gap_mm?:0.1, reflectance_linear?:[0.18,0.18,0.18], replace_stage?:false. Fits one finite passive ground below the visible product once and saves its physical transforms in one undo. Product AABB separation is rechecked on every render.",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/render.stage.ground.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.stage.ground.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.stage.ground.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.stage.ground.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.stage.ground.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.stage.ground.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.stage.ground.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.stage.ground.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.stage.ground.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.stage.ground.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.stage.ground.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
