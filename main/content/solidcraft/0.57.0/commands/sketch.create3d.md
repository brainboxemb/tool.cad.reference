{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "sketch.create3d",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/sketch.create3d.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/sketch.create3d.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/sketch.create3d.json)

## Input JSON Schema

Start a 3D sketch with no plane to choose: a new sketch with 3D Sketch on, opened for editing, so \`sketch.line3d\`, \`sketch.spline3d\`, \`sketch.arc3d\` and \`sketch.point3d\` draw in it at once. The sketch rests on the XY origin plane of the active component, and its curves may leave that plane. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string \| null ` | No | The sketch's name. Default: numbered. | default: ` null ` |
| ` view ` | ` integer \| null ` | No | Open Model view to edit in; defaults to the focused or most recent Model view. | default: ` null `; minimum: ` 1 `; maximum: ` 9007199254740992 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Start a 3D sketch with no plane to choose: a new sketch with 3D Sketch on, opened for\nediting, so `sketch.line3d`, `sketch.spline3d`, `sketch.arc3d` and `sketch.point3d` draw in\nit at once. The sketch rests on the XY origin plane of the active component, and its curves\nmay leave that plane. One undo step.",
  "properties": {
    "name": {
      "default": null,
      "description": "The sketch's name. Default: numbered.",
      "type": [
        "string",
        "null"
      ]
    },
    "view": {
      "default": null,
      "description": "Open Model view to edit in; defaults to the focused or most recent Model view.",
      "format": "uint64",
      "maximum": 9007199254740992,
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "title": "Create3dParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`sketch.create3d\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` sketch ` | ` integer ` | Yes | The new sketch's feature id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` sketching_view ` | ` integer ` | Yes | The Model view owning this sketch edit. Runtime identity, not a design feature. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `sketch.create3d` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "Its name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sketch": {
      "description": "The new sketch's feature id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "sketching_view": {
      "description": "The Model view owning this sketch edit. Runtime identity, not a design feature.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "sketching_view",
    "sketch",
    "name"
  ],
  "title": "Create3dResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name?; view?: open Model view id (defaults to focused or most recent Model). Starts a 3D sketch with no plane to choose: a new sketch with 3D Sketch on, opened for editing, so sketch.line3d, sketch.spline3d, sketch.arc3d and sketch.point3d draw in it at once. It rests on the active component's XY origin plane and its curves may leave that plane. One undo step
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "sketch3d",
  "id": "sketch.create3d",
  "label": "3D Sketch",
  "panel": "",
  "params": "name?; view?: open Model view id (defaults to focused or most recent Model). Starts a 3D sketch with no plane to choose: a new sketch with 3D Sketch on, opened for editing, so sketch.line3d, sketch.spline3d, sketch.arc3d and sketch.point3d draw in it at once. It rests on the active component's XY origin plane and its curves may leave that plane. One undo step",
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
| [0.61.0](../../0.61.0/commands/sketch.create3d.md) | unchanged | output: modified |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.create3d.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.create3d.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.create3d.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.create3d.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.create3d.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
