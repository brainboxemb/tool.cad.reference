{
  "referenceBackend": "solidcraft",
  "referenceCategory": "storage",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "storage.set",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/storage.set.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/storage.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/storage.set.json)

## Input JSON Schema

Replace the calling plugin's main document: one undoable edit.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` document ` | ` not specified ` | Yes | Any JSON, at most 16 MiB written out. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Replace the calling plugin's main document: one undoable edit.",
  "properties": {
    "document": {
      "description": "Any JSON, at most 16 MiB written out."
    }
  },
  "required": [
    "document"
  ],
  "title": "StorageSetParams",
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
document: any JSON, at most 16 MiB → replaces the running plugin's main document in the design, saved in its data_format; only from a plugin's own run; one undoable edit
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "storage.set",
  "label": "Set Plugin Data",
  "panel": "",
  "params": "document: any JSON, at most 16 MiB → replaces the running plugin's main document in the design, saved in its data_format; only from a plugin's own run; one undoable edit",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
