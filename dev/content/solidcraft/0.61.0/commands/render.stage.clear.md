{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.stage.clear",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.stage.clear.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.stage.clear.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.stage.clear.json)

## Input JSON Schema

Remove the stage from a render setup in one undo step. The design's geometry and the setup's lighting stay as they are.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The render setup, saved or new. |  |
| ` set ` | ` object ` | No | Changes to the setup made with the removal, as \`render.settings.set\` takes them: an object of at most 13 setup fields. Default: none. | default: ` {} ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Remove the stage from a render setup in one undo step. The design's geometry and the\nsetup's lighting stay as they are.",
  "properties": {
    "name": {
      "description": "The render setup, saved or new.",
      "type": "string"
    },
    "set": {
      "default": {},
      "description": "Changes to the setup made with the removal, as `render.settings.set` takes them:\nan object of at most 13 setup fields. Default: none.",
      "maxProperties": 13,
      "type": "object"
    }
  },
  "required": [
    "name"
  ],
  "title": "ClearParams",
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
name: setup, set?: setup patch. Removes saved render-only panels atomically; CAD geometry and lighting are unchanged.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_scene",
  "id": "render.stage.clear",
  "label": "Remove Render Stage",
  "panel": "",
  "params": "name: setup, set?: setup patch. Removes saved render-only panels atomically; CAD geometry and lighting are unchanged.",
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
| [0.57.0](../../0.57.0/commands/render.stage.clear.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.stage.clear.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.stage.clear.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.stage.clear.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.stage.clear.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.stage.clear.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.stage.clear.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.stage.clear.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.stage.clear.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.stage.clear.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.stage.clear.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
