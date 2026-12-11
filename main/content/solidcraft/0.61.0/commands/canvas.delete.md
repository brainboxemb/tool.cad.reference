{
  "referenceBackend": "solidcraft",
  "referenceCategory": "canvas",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "canvas.delete",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/canvas.delete.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/canvas.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/canvas.delete.json)

## Input JSON Schema

Remove a canvas or decal from the design. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` canvas ` | [` CanvasRef `](#input-json-schema-type-canvasref) | Yes | The canvas, by id or name. |  |


### Referenced types

#### Input JSON Schema type CanvasRef

` number \| string `

A canvas's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "CanvasRef": {
      "description": "A canvas's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Remove a canvas or decal from the design. One undo step.",
  "properties": {
    "canvas": {
      "$ref": "#/$defs/CanvasRef",
      "description": "The canvas, by id or name."
    }
  },
  "required": [
    "canvas"
  ],
  "title": "CanvasDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`canvas.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` integer ` | Yes | The id the canvas had. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `canvas.delete` returns.",
  "properties": {
    "deleted": {
      "description": "The id the canvas had.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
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
    "deleted"
  ],
  "title": "CanvasDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
canvas: id or name
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "canvas.delete",
  "label": "Delete Canvas",
  "panel": "",
  "params": "canvas: id or name",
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
| [0.57.0](../../0.57.0/commands/canvas.delete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/canvas.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/canvas.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/canvas.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/canvas.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/canvas.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/canvas.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/canvas.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/canvas.delete.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/canvas.delete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/canvas.delete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
