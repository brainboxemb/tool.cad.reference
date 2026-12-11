{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.fill.delete",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.fill.delete.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.fill.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.fill.delete.json)

Delete Sheet Fill

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` fill ` | ` string ` | Yes |  |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "fill": {
      "type": "string"
    }
  },
  "required": [
    "fill"
  ],
  "title": "FillId",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` drawing ` | ` string ` | Yes |  |  |
| ` fill ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "drawing": {
      "type": "string"
    },
    "fill": {
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "drawing",
    "fill"
  ],
  "title": "DeletedFill",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
fill: exact fill id. Removes that fill in one drawing undo step.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "delete",
  "id": "drawing.fill.delete",
  "label": "Delete Sheet Fill",
  "panel": "",
  "params": "fill: exact fill id. Removes that fill in one drawing undo step.",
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
| [0.61.0](../../0.61.0/commands/drawing.fill.delete.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.fill.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.fill.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.fill.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.fill.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.fill.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.fill.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.fill.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/drawing.fill.delete.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
