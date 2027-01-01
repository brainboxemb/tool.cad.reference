{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.symbol.delete",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.symbol.delete.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.symbol.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.symbol.delete.json)

## Input JSON Schema

Delete welds' symbols from the model, or bring them back (W87): the beads stay.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ids ` | ` array ` of (` integer `) | Yes | Weld identities returned by weld.create. |  |
| ` restore ` | ` boolean \| null ` | No | True: the symbols come back instead. |  |


### Structure: ` ids `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete welds' symbols from the model, or bring them back (W87): the beads stay.",
  "properties": {
    "ids": {
      "description": "Weld identities returned by weld.create.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "restore": {
      "description": "True: the symbols come back instead.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "ids"
  ],
  "title": "WeldSymbolDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The welds whose symbols are now deleted or back.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` boolean ` | Yes |  |  |
| ` ids ` | ` array ` of (` integer `) | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` ids `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The welds whose symbols are now deleted or back.",
  "properties": {
    "deleted": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "ids": {
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "ids",
    "deleted"
  ],
  "title": "WeldSymbolDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
ids: weld graphic identities; restore?: bool, the symbols come back → ids, deleted; the beads stay
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "weld.symbol.delete",
  "label": "Delete Weld Symbol",
  "panel": "",
  "params": "ids: weld graphic identities; restore?: bool, the symbols come back → ids, deleted; the beads stay",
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
| 0.73.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
