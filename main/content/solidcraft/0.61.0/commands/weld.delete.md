{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "weld.delete",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/weld.delete.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/weld.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/weld.delete.json)

## Input JSON Schema

Remove one saved weld graphic.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | Weld identity returned by weld.create. | minimum: ` 0 `; format: ` "uint64" ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Remove one saved weld graphic.",
  "properties": {
    "id": {
      "description": "Weld identity returned by weld.create.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "id"
  ],
  "title": "WeldDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Identity of the removed graphic.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Identity of the removed graphic.",
  "properties": {
    "deleted": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "deleted"
  ],
  "title": "WeldDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
id: weld graphic identity → deleted
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "weld.delete",
  "label": "Delete Weld",
  "panel": "",
  "params": "id: weld graphic identity → deleted",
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
| [0.57.0](../../0.57.0/commands/weld.delete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/weld.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/weld.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/weld.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/weld.delete.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
