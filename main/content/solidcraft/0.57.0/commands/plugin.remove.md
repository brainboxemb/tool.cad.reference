{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "plugin.remove",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/plugin.remove.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/plugin.remove.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/plugin.remove.json)

Remove Plugin

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes |  |  |
| ` remove_user_data ` | ` boolean ` | No | Remove this plugin's per-user settings too. Omitted or false keeps them. | default: ` false ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "id": {
      "type": "string"
    },
    "remove_user_data": {
      "default": false,
      "description": "Remove this plugin's per-user settings too. Omitted or false keeps them.",
      "type": "boolean"
    }
  },
  "required": [
    "id"
  ],
  "title": "RemoveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes |  |  |
| ` removed ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "id": {
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "removed": {
      "type": "boolean"
    }
  },
  "required": [
    "id",
    "removed"
  ],
  "title": "RemoveResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: installed plugin id, remove_user_data: optional bool (omitted or false keeps per-user settings, true deletes them too); removes its folder and stored grants without executing code or prompting
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "plugin.remove",
  "label": "Remove Plugin",
  "panel": "",
  "params": "id: installed plugin id, remove_user_data: optional bool (omitted or false keeps per-user settings, true deletes them too); removes its folder and stored grants without executing code or prompting",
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
| [0.61.0](../../0.61.0/commands/plugin.remove.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plugin.remove.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/plugin.remove.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/plugin.remove.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/plugin.remove.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/plugin.remove.md) | metadata changed | input: modified |
| [0.49.0](../../0.49.0/commands/plugin.remove.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/plugin.remove.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/plugin.remove.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/plugin.remove.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
