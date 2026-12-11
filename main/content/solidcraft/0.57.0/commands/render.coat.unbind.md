{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.coat.unbind",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.coat.unbind.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.coat.unbind.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.coat.unbind.json)

Remove Clear Coat

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` expected_revision ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes |  |  |
| ` target ` | ` object ` | Yes | Exact saved definition/feature/component/occurrence\_path, checked by the document type. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "expected_revision": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "type": "string"
    },
    "target": {
      "additionalProperties": true,
      "description": "Exact saved definition/feature/component/occurrence_path, checked by the document type.",
      "type": "object"
    }
  },
  "required": [
    "name",
    "target",
    "expected_revision"
  ],
  "title": "CoatUnbindParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes |  |  |
| ` removed ` | ` boolean ` | Yes |  |  |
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
    "name": {
      "type": "string"
    },
    "removed": {
      "type": "boolean"
    }
  },
  "required": [
    "name",
    "removed"
  ],
  "title": "CoatUnbindResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name; target: exact saved definition/feature/component/occurrence_path; expected_revision. Removes only that stable coat assignment in one undo, without device or file access.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "render.coat.unbind",
  "label": "Remove Clear Coat",
  "panel": "",
  "params": "name; target: exact saved definition/feature/component/occurrence_path; expected_revision. Removes only that stable coat assignment in one undo, without device or file access.",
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
| [0.61.0](../../0.61.0/commands/render.coat.unbind.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.coat.unbind.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.coat.unbind.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.coat.unbind.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.coat.unbind.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.coat.unbind.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.coat.unbind.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.coat.unbind.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.coat.unbind.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.coat.unbind.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.coat.unbind.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
