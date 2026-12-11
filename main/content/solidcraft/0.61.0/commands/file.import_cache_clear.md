{
  "referenceBackend": "solidcraft",
  "referenceCategory": "file",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "file.import_cache_clear",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/file.import_cache_clear.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/file.import_cache_clear.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/file.import_cache_clear.json)

Clear Reused Imports

## Input JSON Schema


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "title": "ImportCacheClearParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` removed ` | ` integer ` | Yes | Number of cached imports removed. Open designs and stand-up answers are retained. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "removed": {
      "description": "Number of cached imports removed. Open designs and stand-up answers are retained.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "removed"
  ],
  "title": "ImportCacheClearResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
→ removed: number of local cached imports (and models kept for designs opened here) deleted; leaves open designs and remembered stand-up answers unchanged
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "file.import_cache_clear",
  "label": "Clear Reused Imports",
  "panel": "",
  "params": "→ removed: number of local cached imports (and models kept for designs opened here) deleted; leaves open designs and remembered stand-up answers unchanged",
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
| 0.61.0 (current) | metadata changed | unchanged |
| [0.57.0](../../0.57.0/commands/file.import_cache_clear.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/file.import_cache_clear.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/file.import_cache_clear.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/file.import_cache_clear.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/file.import_cache_clear.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/file.import_cache_clear.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/file.import_cache_clear.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/file.import_cache_clear.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/file.import_cache_clear.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/file.import_cache_clear.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/file.import_cache_clear.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
