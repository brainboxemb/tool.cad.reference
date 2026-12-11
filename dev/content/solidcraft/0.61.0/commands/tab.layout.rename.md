{
  "referenceBackend": "solidcraft",
  "referenceCategory": "tab",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "tab.layout.rename",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/tab.layout.rename.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/tab.layout.rename.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/tab.layout.rename.json)

## Input JSON Schema

Rename a layout. The checked request is also the reply.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The name of an existing layout. |  |
| ` new_name ` | ` string ` | Yes | 1 to 64 characters after trimming, without control characters. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rename a layout. The checked request is also the reply.",
  "properties": {
    "name": {
      "description": "The name of an existing layout.",
      "type": "string"
    },
    "new_name": {
      "description": "1 to 64 characters after trimming, without control characters.",
      "type": "string"
    }
  },
  "required": [
    "name",
    "new_name"
  ],
  "title": "TabLayoutRenameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Rename a layout. The checked request is also the reply.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The name of an existing layout. |  |
| ` new_name ` | ` string ` | Yes | 1 to 64 characters after trimming, without control characters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rename a layout. The checked request is also the reply.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "name": {
      "description": "The name of an existing layout.",
      "type": "string"
    },
    "new_name": {
      "description": "1 to 64 characters after trimming, without control characters.",
      "type": "string"
    }
  },
  "required": [
    "name",
    "new_name"
  ],
  "title": "TabLayoutRenameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name: a saved view layout; new_name: 1 to 64 characters after trimming, no control characters → name, new_name
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "tab.layout.rename",
  "label": "Rename Saved View Layout",
  "panel": "",
  "params": "name: a saved view layout; new_name: 1 to 64 characters after trimming, no control characters → name, new_name",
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
| [0.57.0](../../0.57.0/commands/tab.layout.rename.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/tab.layout.rename.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/tab.layout.rename.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/tab.layout.rename.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/tab.layout.rename.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/tab.layout.rename.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/tab.layout.rename.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/tab.layout.rename.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
