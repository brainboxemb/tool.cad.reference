{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "render.library.surface.unbind",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/render.library.surface.unbind.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/render.library.surface.unbind.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/render.library.surface.unbind.json)

## Input JSON Schema

Remove one body's surface binding from a render setup, in one undo step. The design's geometry, and any render device, aren't needed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The saved render setup. A name that no setup has is refused. |  |
| ` target ` | ` object ` | Yes | A body, by the identity a render setup keeps for it, as the setup's \`surfaces\` or \`optics\` list gives it. A component and its occurrence path are both 0 and empty for a body outside components. |  |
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

### Structure: ` target `

- ` component ` — ` integer ` (required in this object): The id of the component the body is in, or 0 outside components. minimum: ` 0 `
- ` definition ` — ` string ` (required in this object): The design or component definition that holds the body: 1 to 1024 bytes, without control characters.
- ` feature ` — ` integer ` (required in this object): The id of the feature that made the body: 1 or more. minimum: ` 1 `
- ` occurrence_path ` — ` array ` of (` integer `) (required in this object): The occurrence ids from the top of the design down to the body's occurrence, each 1 or more and none twice; empty outside components.
    - ` Array item ` — ` integer `: minimum: ` 1 `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Remove one body's surface binding from a render setup, in one undo step. The design's\ngeometry, and any render device, aren't needed.",
  "properties": {
    "name": {
      "description": "The saved render setup. A name that no setup has is refused.",
      "type": "string"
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
    "target": {
      "additionalProperties": false,
      "description": "A body, by the identity a render setup keeps for it, as the setup's `surfaces` or `optics` list gives it. A component and its occurrence path are both 0 and empty for a body outside components.",
      "properties": {
        "component": {
          "description": "The id of the component the body is in, or 0 outside components.",
          "minimum": 0,
          "type": "integer"
        },
        "definition": {
          "description": "The design or component definition that holds the body: 1 to 1024 bytes, without control characters.",
          "type": "string"
        },
        "feature": {
          "description": "The id of the feature that made the body: 1 or more.",
          "minimum": 1,
          "type": "integer"
        },
        "occurrence_path": {
          "description": "The occurrence ids from the top of the design down to the body's occurrence, each 1 or more and none twice; empty outside components.",
          "items": {
            "minimum": 1,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "required": [
        "definition",
        "feature",
        "component",
        "occurrence_path"
      ],
      "type": "object"
    }
  },
  "required": [
    "name",
    "target"
  ],
  "title": "SurfaceUnbindParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`render.library.surface.unbind\` returns: \`SurfaceBindingSaved\` and whether anything was removed, as \`render.optics.unbind\` says it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` geometry_and_physical_materials_unchanged ` | ` boolean ` | Yes | Always true: the design's geometry and physical materials don't change. |  |
| ` mapping_space ` | ` string ` | Yes | Always \`definition\_local\_mm\`: the maps are placed in the body's own millimetres. |  |
| ` name ` | ` string ` | Yes | The render setup. |  |
| ` removed ` | ` boolean ` | Yes | Whether the body had a surface binding to remove. With no \`set\` patch, \`false\` leaves the setup as it was; a \`set\` patch is saved either way. |  |
| ` setup ` | ` not specified ` | Yes | The setup as saved, as the render settings commands give it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `render.library.surface.unbind` returns: `SurfaceBindingSaved` and whether anything was\nremoved, as `render.optics.unbind` says it.",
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
    "removed": {
      "description": "Whether the body had a surface binding to remove. With no `set` patch, `false` leaves the\nsetup as it was; a `set` patch is saved either way.",
      "type": "boolean"
    },
    "setup": {
      "description": "The setup as saved, as the render settings commands give it."
    }
  },
  "required": [
    "name",
    "setup",
    "removed",
    "mapping_space",
    "geometry_and_physical_materials_unchanged"
  ],
  "title": "SurfaceBindingRemoved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name: setup, target: saved definition/feature/component/occurrence_path, set?: setup patch. Removes only that explicit binding in one undo; no device or current geometry required. Replies removed: false, with the setup unchanged, when the body had no binding.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "render.library.surface.unbind",
  "label": "Remove Surface Binding",
  "panel": "",
  "params": "name: setup, target: saved definition/feature/component/occurrence_path, set?: setup patch. Removes only that explicit binding in one undo; no device or current geometry required. Replies removed: false, with the setup unchanged, when the body had no binding.",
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
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
