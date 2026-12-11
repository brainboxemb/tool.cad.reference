{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.stage.backdrop",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.stage.backdrop.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.stage.backdrop.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.stage.backdrop.json)

## Input JSON Schema

Fit a floor and a wall, or a curved cyclorama of 24 flat strips, behind the visible product, facing the setup's camera, and save it with the render setup in one undo step. The setup must render with the CPU raytracer or the GPU path tracer. World +Z is up. This is a finite background, not an infinite floor or a smooth CAD face.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` expected_revision ` | ` integer ` | Yes | The design's revision when the caller last read it, as \`document.inspect\` gives it. If the design changed since, the call is refused: read it again and retry. | minimum: ` 0 `; format: ` "uint64" ` |
| ` kind ` | [` BackdropKind `](#input-json-schema-type-backdropkind) | Yes |  |  |
| ` name ` | ` string ` | Yes | The render setup, saved or new. |  |
| ` reflectance_linear ` | ` array ` of (` number `) | No | How much light the panels reflect, as linear red, green and blue: each 0 to 1. Default: 0.18 each. | default: ` [0.18, 0.18, 0.18] `; minItems: ` 3 `; maxItems: ` 3 ` |
| ` replace_stage ` | ` boolean ` | No | Replace a stage the setup already has. Without it, such a setup is refused. | default: ` false ` |
| ` set ` | ` object ` | No | Changes to the setup before the backdrop is fitted, as \`render.settings.set\` takes them: an object of at most 13 setup fields. Default: none. | default: ` {} ` |


### Structure: ` reflectance_linear `

- ` Array item ` — ` number `: format: ` "double" `

### Referenced types

#### Input JSON Schema type BackdropKind

` "floor_wall" ` \| ` "cyclorama" `

The backdrop's shape.

- ` oneOf 1 ` — ` "floor_wall" `: A floor and a flat wall.
- ` oneOf 2 ` — ` "cyclorama" `: A floor that curves up into the wall, in 24 flat strips.

### Exact Input JSON Schema

```json
{
  "$defs": {
    "BackdropKind": {
      "description": "The backdrop's shape.",
      "oneOf": [
        {
          "const": "floor_wall",
          "description": "A floor and a flat wall.",
          "type": "string"
        },
        {
          "const": "cyclorama",
          "description": "A floor that curves up into the wall, in 24 flat strips.",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Fit a floor and a wall, or a curved cyclorama of 24 flat strips, behind the visible product,\nfacing the setup's camera, and save it with the render setup in one undo step. The setup\nmust render with the CPU raytracer or the GPU path tracer. World +Z is up. This is a finite\nbackground, not an infinite floor or a smooth CAD face.",
  "properties": {
    "expected_revision": {
      "description": "The design's revision when the caller last read it, as `document.inspect` gives it. If\nthe design changed since, the call is refused: read it again and retry.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "kind": {
      "$ref": "#/$defs/BackdropKind"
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
      "description": "How much light the panels reflect, as linear red, green and blue: each 0 to 1.\nDefault: 0.18 each.",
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
      "description": "Changes to the setup before the backdrop is fitted, as `render.settings.set` takes them:\nan object of at most 13 setup fields. Default: none.",
      "maxProperties": 13,
      "type": "object"
    }
  },
  "required": [
    "name",
    "kind",
    "expected_revision"
  ],
  "title": "BackdropParams",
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
name: typed raytrace setup, set?: setup patch, kind: floor_wall or cyclorama, reflectance_linear?: [0.18,0.18,0.18], expected_revision: reviewed revision, replace_stage?:false. Fits a finite floor/wall or a 24-strip polygonal cyclorama behind the visible subject using the saved camera azimuth; world +Z up and a minimum one-mm stage envelope. Preserves subject geometry, lighting, output, pose and engineering materials; one undo and rechecked product separation. Not an infinite/analytically smooth/terrain background.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_scene",
  "id": "render.stage.backdrop",
  "label": "Save Physical Render Background",
  "panel": "",
  "params": "name: typed raytrace setup, set?: setup patch, kind: floor_wall or cyclorama, reflectance_linear?: [0.18,0.18,0.18], expected_revision: reviewed revision, replace_stage?:false. Fits a finite floor/wall or a 24-strip polygonal cyclorama behind the visible subject using the saved camera azimuth; world +Z up and a minimum one-mm stage envelope. Preserves subject geometry, lighting, output, pose and engineering materials; one undo and rechecked product separation. Not an infinite/analytically smooth/terrain background.",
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
| [0.61.0](../../0.61.0/commands/render.stage.backdrop.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.stage.backdrop.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.stage.backdrop.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.stage.backdrop.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.stage.backdrop.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.stage.backdrop.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.stage.backdrop.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.stage.backdrop.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.stage.backdrop.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.stage.backdrop.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.stage.backdrop.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
