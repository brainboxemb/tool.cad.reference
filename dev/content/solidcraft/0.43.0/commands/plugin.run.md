{
  "referenceBackend": "solidcraft",
  "referenceCategory": "plugin",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "plugin.run",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/plugin.run.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/plugin.run.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/plugin.run.json)

Run Plugin

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` approval ` | ` string ` | Yes | Exact approval hash returned by plugin.inspect, after permission review. |  |
| ` entry ` | ` string ` | Yes |  |  |
| ` path ` | ` string ` | Yes |  |  |
| ` params ` | ` not specified ` | No |  | default: ` {} ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "approval": {
      "description": "Exact approval hash returned by plugin.inspect, after permission review.",
      "type": "string"
    },
    "entry": {
      "type": "string"
    },
    "params": {
      "default": {}
    },
    "path": {
      "type": "string"
    }
  },
  "required": [
    "path",
    "approval",
    "entry"
  ],
  "title": "RunParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` result ` | ` any ` | Yes |  |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |
| ` sketch_exits ` | ` array ` of (` integer \| null `) | No | Sketches closed by accepted guest commands, for the caller's authoring-state cleanup. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` sketch_exits `

- ` Array item ` — ` integer \| null `: minimum: ` 0 `; format: ` "uint64" `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "result": true,
    "sketch_exits": {
      "description": "Sketches closed by accepted guest commands, for the caller's authoring-state cleanup.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "type": "array"
    }
  },
  "required": [
    "result"
  ],
  "title": "RunResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
path, approval: exact hash from plugin.inspect after reviewing permissions, entry, params?: JSON; explicit native Wasm component execution, one undo step; errors discard all edits
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "play",
  "id": "plugin.run",
  "label": "Run Plugin",
  "panel": "",
  "params": "path, approval: exact hash from plugin.inspect after reviewing permissions, entry, params?: JSON; explicit native Wasm component execution, one undo step; errors discard all edits",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/plugin.run.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/plugin.run.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/plugin.run.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/plugin.run.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/plugin.run.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/plugin.run.md) | unchanged | input: modified |
| [0.50.0](../../0.50.0/commands/plugin.run.md) | unchanged | output: modified |
| [0.49.0](../../0.49.0/commands/plugin.run.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/plugin.run.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/plugin.run.md) | metadata changed | input: modified, output: modified |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/plugin.run.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
