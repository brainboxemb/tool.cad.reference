{
  "referenceBackend": "solidcraft",
  "referenceCategory": "note",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "note.delete",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/note.delete.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/note.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/note.delete.json)

## Input JSON Schema

Delete a note.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` note ` | ` integer ` | Yes | The note's id. | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete a note.",
  "properties": {
    "note": {
      "description": "The note's id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "note"
  ],
  "title": "NoteDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The result of \`note.delete\`: the id that was removed.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The result of `note.delete`: the id that was removed.",
  "properties": {
    "deleted": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "deleted"
  ],
  "title": "NoteDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
note: id → deleted: id
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "note.delete",
  "label": "Delete Note",
  "panel": "",
  "params": "note: id → deleted: id",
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
| [0.57.0](../../0.57.0/commands/note.delete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/note.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/note.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/note.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/note.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/note.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/note.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/note.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/note.delete.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/note.delete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/note.delete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
