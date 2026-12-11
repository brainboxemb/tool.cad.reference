{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "render.result.discard",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/render.result.discard.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/render.result.discard.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/render.result.discard.json)

## Input JSON Schema

Select or discard a retained result without editing a design.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` index ` | ` integer ` | Yes | Zero-based index, oldest first. The result must still be retained. | minimum: ` 0 `; maximum: ` 7 `; format: ` "uint32" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Select or discard a retained result without editing a design.",
  "properties": {
    "index": {
      "description": "Zero-based index, oldest first. The result must still be retained.",
      "format": "uint32",
      "maximum": 7,
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "index"
  ],
  "title": "ResultIndex",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Select or discard a retained result without editing a design.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` index ` | ` integer ` | Yes | Zero-based index, oldest first. The result must still be retained. | minimum: ` 0 `; maximum: ` 7 `; format: ` "uint32" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Select or discard a retained result without editing a design.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "index": {
      "description": "Zero-based index, oldest first. The result must still be retained.",
      "format": "uint32",
      "maximum": 7,
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "index"
  ],
  "title": "ResultIndex",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
index: integer 0..7, oldest first; must be retained. Drops only that transient result, selecting the newest remaining result if necessary; echoes index.
```

```json
{
  "disabled_reason": "no completed render results are retained",
  "enabled": false,
  "icon": "delete",
  "id": "render.result.discard",
  "label": "Discard Render Result",
  "panel": "",
  "params": "index: integer 0..7, oldest first; must be retained. Drops only that transient result, selecting the newest remaining result if necessary; echoes index.",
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
| [0.57.0](../../0.57.0/commands/render.result.discard.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.result.discard.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.result.discard.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.result.discard.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.result.discard.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.result.discard.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.result.discard.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.result.discard.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.result.discard.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.result.discard.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.result.discard.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
