{
  "referenceBackend": "solidcraft",
  "referenceCategory": "render",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "render.preflight.copy",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/render.preflight.copy.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/render.preflight.copy.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/render.preflight.copy.json)

Copy Render Check Report

## Input JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` text ` | ` string ` | Yes | Report text, bounded to 65536 UTF-8 bytes by the command handler. | minLength: ` 1 `; maxLength: ` 65536 ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "text": {
      "description": "Report text, bounded to 65536 UTF-8 bytes by the command handler.",
      "maxLength": 65536,
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "text"
  ],
  "title": "CheckReport",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` text ` | ` string ` | Yes | Report text, bounded to 65536 UTF-8 bytes by the command handler. | minLength: ` 1 `; maxLength: ` 65536 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "text": {
      "description": "Report text, bounded to 65536 UTF-8 bytes by the command handler.",
      "maxLength": 65536,
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "text"
  ],
  "title": "CheckReport",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
text: nonempty report, at most 65536 bytes. Validated clipboard request; headless echo only, never renders or edits a design.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "copy",
  "id": "render.preflight.copy",
  "label": "Copy Render Check Report",
  "panel": "",
  "params": "text: nonempty report, at most 65536 bytes. Validated clipboard request; headless echo only, never renders or edits a design.",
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
| [0.61.0](../../0.61.0/commands/render.preflight.copy.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/render.preflight.copy.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/render.preflight.copy.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/render.preflight.copy.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/render.preflight.copy.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/render.preflight.copy.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/render.preflight.copy.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/render.preflight.copy.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/render.preflight.copy.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/render.preflight.copy.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/render.preflight.copy.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
