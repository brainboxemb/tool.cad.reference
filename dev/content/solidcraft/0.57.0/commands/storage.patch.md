{
  "referenceBackend": "solidcraft",
  "referenceCategory": "storage",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "storage.patch",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/storage.patch.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/storage.patch.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/storage.patch.json)

## Input JSON Schema

Change the calling plugin's main document with an RFC 7396 merge patch: one undoable edit.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` patch ` | ` not specified ` | Yes | The merge patch: objects merge key by key, \`null\` removes a key, anything else replaces. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change the calling plugin's main document with an RFC 7396 merge patch: one undoable edit.",
  "properties": {
    "patch": {
      "description": "The merge patch: objects merge key by key, `null` removes a key, anything else replaces."
    }
  },
  "required": [
    "patch"
  ],
  "title": "StoragePatchParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What a write left.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bytes ` | ` integer ` | Yes | The main document's size, written out. | minimum: ` 0 `; format: ` "uint64" ` |
| ` format ` | ` integer ` | Yes | The format the data is now saved in: the running plugin's. | minimum: ` 0 `; format: ` "uint32" ` |
| ` plugin ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What a write left.",
  "properties": {
    "bytes": {
      "description": "The main document's size, written out.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "format": {
      "description": "The format the data is now saved in: the running plugin's.",
      "format": "uint32",
      "minimum": 0,
      "type": "integer"
    },
    "plugin": {
      "type": "string"
    }
  },
  "required": [
    "plugin",
    "format",
    "bytes"
  ],
  "title": "StorageWritten",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
patch: an RFC 7396 merge patch → applied to the running plugin's main document; only from a plugin's own run; one undoable edit
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "storage.patch",
  "label": "Patch Plugin Data",
  "panel": "",
  "params": "patch: an RFC 7396 merge patch → applied to the running plugin's main document; only from a plugin's own run; one undoable edit",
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
| [0.61.0](../../0.61.0/commands/storage.patch.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/storage.patch.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/storage.patch.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/storage.patch.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/storage.patch.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/storage.patch.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/storage.patch.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/storage.patch.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/storage.patch.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
