{
  "referenceBackend": "solidcraft",
  "referenceCategory": "weld",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "weld.symbol.visibility",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/weld.symbol.visibility.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/weld.symbol.visibility.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/weld.symbol.visibility.json)

## Input JSON Schema

Show or hide welds' symbols in the 3D view, each on its own (#24180, W18).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` ids ` | ` array ` of (` integer `) | Yes | Weld identities returned by weld.create: 1 to 10000, each once. |  |
| ` visible ` | ` boolean ` | Yes | True shows their symbols, false hides them. |  |


### Structure: ` ids `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show or hide welds' symbols in the 3D view, each on its own (#24180, W18).",
  "properties": {
    "ids": {
      "description": "Weld identities returned by weld.create: 1 to 10000, each once.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "visible": {
      "description": "True shows their symbols, false hides them.",
      "type": "boolean"
    }
  },
  "required": [
    "ids",
    "visible"
  ],
  "title": "WeldSymbolVisibilityParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The welds whose symbol changed; one already as asked is left out.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` integer `) | Yes |  |  |
| ` visible ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` changed `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The welds whose symbol changed; one already as asked is left out.",
  "properties": {
    "changed": {
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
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
    },
    "visible": {
      "type": "boolean"
    }
  },
  "required": [
    "changed",
    "visible"
  ],
  "title": "WeldSymbolVisibility",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
ids: [weld graphic identity], 1..10000, each once; visible: bool → changed: [ids whose symbol changed], visible; each weld's symbol in the 3D view on its own, beside the Weld Symbols kind's eye that shows or hides them all; one undo step, none when nothing changes
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "weld.symbol.visibility",
  "label": "Show or Hide Weld Symbols",
  "panel": "",
  "params": "ids: [weld graphic identity], 1..10000, each once; visible: bool → changed: [ids whose symbol changed], visible; each weld's symbol in the 3D view on its own, beside the Weld Symbols kind's eye that shows or hides them all; one undo step, none when nothing changes",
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
