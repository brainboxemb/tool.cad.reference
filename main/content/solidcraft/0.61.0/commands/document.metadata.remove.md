{
  "referenceBackend": "solidcraft",
  "referenceCategory": "document",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "document.metadata.remove",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/document.metadata.remove.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/document.metadata.remove.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/document.metadata.remove.json)

## Input JSON Schema

Remove design properties in one undo step: \`key\`, or \`keys\` for several. Any key can go, also one another tool wrote; a key that isn't there is left out of \`removed\`.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` key ` | ` string \| null ` | No | The property to remove. Not with \`keys\`. | default: ` null ` |
| ` keys ` | ` array \| null ` | No | The properties to remove, at most 256. Not with \`key\`. | default: ` null ` |


### Structure: ` keys `

- ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Remove design properties in one undo step: `key`, or `keys` for several. Any key can go,\nalso one another tool wrote; a key that isn't there is left out of `removed`.",
  "properties": {
    "key": {
      "default": null,
      "description": "The property to remove. Not with `keys`.",
      "type": [
        "string",
        "null"
      ]
    },
    "keys": {
      "default": null,
      "description": "The properties to remove, at most 256. Not with `key`.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "title": "MetadataRemoveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`document.metadata.remove\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` metadata ` | ` object ` | Yes | The design's metadata object after the change. |  |
| ` removed ` | ` array ` of (` string `) | Yes | The keys that were there and are removed, each once, in the order asked. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` removed `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `document.metadata.remove` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "metadata": {
      "additionalProperties": true,
      "description": "The design's metadata object after the change.",
      "type": "object"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "removed": {
      "description": "The keys that were there and are removed, each once, in the order asked.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "metadata",
    "removed"
  ],
  "title": "MetadataRemoveResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
key, or keys: [keys] (any key, also one another tool wrote) → metadata, removed: [keys that were there]
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "document.metadata.remove",
  "label": "Remove Design Property",
  "panel": "",
  "params": "key, or keys: [keys] (any key, also one another tool wrote) → metadata, removed: [keys that were there]",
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
| [0.57.0](../../0.57.0/commands/document.metadata.remove.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/document.metadata.remove.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/document.metadata.remove.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/document.metadata.remove.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/document.metadata.remove.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/document.metadata.remove.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/document.metadata.remove.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/document.metadata.remove.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/document.metadata.remove.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/document.metadata.remove.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/document.metadata.remove.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
