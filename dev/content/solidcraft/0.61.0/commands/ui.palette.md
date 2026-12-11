{
  "referenceBackend": "solidcraft",
  "referenceCategory": "ui",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "ui.palette",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/ui.palette.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/ui.palette.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/ui.palette.json)

## Input JSON Schema

Command search is UI-owned and takes no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Command search is UI-owned and takes no parameters.",
  "title": "PaletteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Headless sessions refuse to open command search and produce no result.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Headless sessions refuse to open command search and produce no result.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "title": "PaletteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Open command search in the app. Headless calls are refused without changing the design
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "zoom",
  "id": "ui.palette",
  "label": "Search Commands",
  "panel": "",
  "params": "Open command search in the app. Headless calls are refused without changing the design",
  "shortcut": "S",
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
| [0.57.0](../../0.57.0/commands/ui.palette.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/ui.palette.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/ui.palette.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/ui.palette.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/ui.palette.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/ui.palette.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/ui.palette.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/ui.palette.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/ui.palette.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/ui.palette.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/ui.palette.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
