{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "plugin.revoke",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/plugin.revoke.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/plugin.revoke.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/plugin.revoke.json)

Revoke Plugin Approvals

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes |  |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "id": {
      "type": "string"
    }
  },
  "required": [
    "id"
  ],
  "title": "RevokeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` string ` | Yes |  |  |
| ` revoked ` | ` boolean ` | Yes | Whether anything was approved for it. |  |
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
    "revoked": {
      "description": "Whether anything was approved for it.",
      "type": "boolean"
    }
  },
  "required": [
    "id",
    "revoked"
  ],
  "title": "RevokeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: plugin id; takes back everything approved for it and keeps it installed: it runs with nothing granted until it is installed again with approvals
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "plugin.revoke",
  "label": "Revoke Plugin Approvals",
  "panel": "",
  "params": "id: plugin id; takes back everything approved for it and keeps it installed: it runs with nothing granted until it is installed again with approvals",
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
| [0.57.0](../../0.57.0/commands/plugin.revoke.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plugin.revoke.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/plugin.revoke.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/plugin.revoke.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/plugin.revoke.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/plugin.revoke.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/plugin.revoke.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/plugin.revoke.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/plugin.revoke.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
