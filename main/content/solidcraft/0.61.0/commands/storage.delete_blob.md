{
  "referenceBackend": "solidcraft",
  "referenceCategory": "storage",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "storage.delete_blob",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/storage.delete_blob.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/storage.delete_blob.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/storage.delete_blob.json)

## Input JSON Schema

Delete one of the calling plugin's files: one undoable edit.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete one of the calling plugin's files: one undoable edit.",
  "properties": {
    "name": {
      "type": "string"
    }
  },
  "required": [
    "name"
  ],
  "title": "StorageDeleteBlobParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`storage.delete\_blob\` did.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` boolean ` | Yes | False when there was no such file. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `storage.delete_blob` did.",
  "properties": {
    "deleted": {
      "description": "False when there was no such file.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "type": "string"
    }
  },
  "required": [
    "name",
    "deleted"
  ],
  "title": "BlobDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name → deletes one of the running plugin's files in the design; only from a plugin's own run; one undoable edit
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "storage.delete_blob",
  "label": "Delete Plugin File",
  "panel": "",
  "params": "name → deletes one of the running plugin's files in the design; only from a plugin's own run; one undoable edit",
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
| [0.57.0](../../0.57.0/commands/storage.delete_blob.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/storage.delete_blob.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/storage.delete_blob.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/storage.delete_blob.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/storage.delete_blob.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/storage.delete_blob.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/storage.delete_blob.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/storage.delete_blob.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/storage.delete_blob.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
