{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.library.surface.bind",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.library.surface.bind.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.library.surface.bind.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.library.surface.bind.json)

## Input JSON Schema

Bind a body of a render setup to a library surface's authored maps, for the CPU or GPU renderer, in one undo step. The binding keeps the maps' exact source hashes and the body's identity, mapped in the body's own millimetres, so it follows the body when it moves. Needs a build with the bundled render library and a CPU or GPU setup.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The render setup, saved or new. |  |
| ` surface ` | ` object ` | Yes | The library surface and where it goes on the body, as \`render.library.surface.prepare\` takes it. |  |
| ` replace ` | ` boolean ` | No | Replace a binding the body already has. Without it, such a body is refused. | default: ` false ` |
| ` set ` | ` object ` | No | Changes to the setup made with the binding, as \`render.settings.set\` takes them: at most 13 of the setup's fields. Default: none. | default: ` {} ` |


### Structure: ` set `

- ` backend ` — ` not specified `
- ` background ` — ` not specified `
- ` camera ` — ` not specified `
- ` environment_intensity ` — ` not specified `
- ` environment_rotation ` — ` not specified `
- ` exposure_ev ` — ` not specified `
- ` format ` — ` not specified `
- ` height ` — ` not specified `
- ` job ` — ` not specified `
- ` mode ` — ` not specified `
- ` optics ` — ` not specified `
- ` stage ` — ` not specified `
- ` surfaces ` — ` not specified `
- ` width ` — ` not specified `

### Structure: ` surface `

- ` body_index ` — ` integer ` (required in this object): The body's place in the render scene, from 0, as \`render.library.targets\` gives it. minimum: ` 0 `
- ` body_name ` — ` string ` (required in this object): The body's name at that place, as \`render.library.targets\` gives it; a body that moved in the list is refused.
- ` id ` — ` string ` (required in this object): The surface: \`SURF-\` and its number, as \`render.library.list\` gives it.
- ` origin ` — ` array \| null `: Where the maps start, in mm, as \[x, y, z\]. Default: the centre of the body's bounding box. minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` plane ` — ` string `: The plane the maps lie in: \`xy\`, \`yz\` or \`zx\`. Default: xy. enum: ` ["xy", "yz", "zx"] `
- ` scale ` — ` number `: How much larger than authored the maps repeat: 0.001 to 1000. Default: 1. minimum: ` 0.001 `; maximum: ` 1000 `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Bind a body of a render setup to a library surface's authored maps, for the CPU or GPU renderer,\nin one undo step. The binding keeps the maps' exact source hashes and the body's identity,\nmapped in the body's own millimetres, so it follows the body when it moves. Needs a build with\nthe bundled render library and a CPU or GPU setup.",
  "properties": {
    "name": {
      "description": "The render setup, saved or new.",
      "type": "string"
    },
    "replace": {
      "default": false,
      "description": "Replace a binding the body already has. Without it, such a body is refused.",
      "type": "boolean"
    },
    "set": {
      "additionalProperties": false,
      "default": {},
      "description": "Changes to the setup made with the binding, as `render.settings.set` takes them: at most 13 of the setup's fields. Default: none.",
      "maxProperties": 13,
      "properties": {
        "backend": {},
        "background": {},
        "camera": {},
        "environment_intensity": {},
        "environment_rotation": {},
        "exposure_ev": {},
        "format": {},
        "height": {},
        "job": {},
        "mode": {},
        "optics": {},
        "stage": {},
        "surfaces": {},
        "width": {}
      },
      "type": "object"
    },
    "surface": {
      "additionalProperties": false,
      "description": "The library surface and where it goes on the body, as `render.library.surface.prepare` takes it.",
      "properties": {
        "body_index": {
          "description": "The body's place in the render scene, from 0, as `render.library.targets` gives it.",
          "minimum": 0,
          "type": "integer"
        },
        "body_name": {
          "description": "The body's name at that place, as `render.library.targets` gives it; a body that moved in the list is refused.",
          "type": "string"
        },
        "id": {
          "description": "The surface: `SURF-` and its number, as `render.library.list` gives it.",
          "type": "string"
        },
        "origin": {
          "description": "Where the maps start, in mm, as [x, y, z]. Default: the centre of the body's bounding box.",
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "plane": {
          "description": "The plane the maps lie in: `xy`, `yz` or `zx`. Default: xy.",
          "enum": [
            "xy",
            "yz",
            "zx"
          ],
          "type": "string"
        },
        "scale": {
          "description": "How much larger than authored the maps repeat: 0.001 to 1000. Default: 1.",
          "maximum": 1000,
          "minimum": 0.001,
          "type": "number"
        }
      },
      "required": [
        "id",
        "body_index",
        "body_name"
      ],
      "type": "object"
    }
  },
  "required": [
    "name",
    "surface"
  ],
  "title": "SurfaceBindParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.library.surface.bind\` and \`render.library.surface.unbind\` return.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` geometry_and_physical_materials_unchanged ` | ` boolean ` | Yes | Always true: the design's geometry and physical materials don't change. |  |
| ` mapping_space ` | ` string ` | Yes | Always \`definition\_local\_mm\`: the maps are placed in the body's own millimetres. |  |
| ` name ` | ` string ` | Yes | The render setup. |  |
| ` setup ` | ` not specified ` | Yes | The setup as saved, as the render settings commands give it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.library.surface.bind` and `render.library.surface.unbind` return.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "geometry_and_physical_materials_unchanged": {
      "description": "Always true: the design's geometry and physical materials don't change.",
      "type": "boolean"
    },
    "mapping_space": {
      "description": "Always `definition_local_mm`: the maps are placed in the body's own millimetres.",
      "type": "string"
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
    }
  },
  "required": [
    "name",
    "setup",
    "mapping_space",
    "geometry_and_physical_materials_unchanged"
  ],
  "title": "SurfaceBindingSaved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name: CPU or GPU setup; set?: setup patch; surface: same input as render.library.surface.prepare; replace?: false. Pins exact source hashes and definition/feature/occurrence identity with local-mm mapping in one undo. No paths, mesh ordinals or physical material changes.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "render.library.surface.bind",
  "label": "Save Surface Binding",
  "panel": "",
  "params": "name: CPU or GPU setup; set?: setup patch; surface: same input as render.library.surface.prepare; replace?: false. Pins exact source hashes and definition/feature/occurrence identity with local-mm mapping in one undo. No paths, mesh ordinals or physical material changes.",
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
| [0.57.0](../../0.57.0/commands/render.library.surface.bind.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.library.surface.bind.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.library.surface.bind.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.library.surface.bind.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.library.surface.bind.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.library.surface.bind.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.library.surface.bind.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.library.surface.bind.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.library.surface.bind.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.library.surface.bind.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.library.surface.bind.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
