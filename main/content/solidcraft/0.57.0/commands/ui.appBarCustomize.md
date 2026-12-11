{
  "referenceBackend": "solidcraft",
  "referenceCategory": "ui",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "ui.appBarCustomize",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/ui.appBarCustomize.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/ui.appBarCustomize.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/ui.appBarCustomize.json)

## Input JSON Schema

Validate access to the app-owned editor. Only an interactive start toggles its tray.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Validate access to the app-owned editor. Only an interactive start toggles its tray.",
  "title": "AppBarCustomizeParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` available ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "properties": {
    "available": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "available"
  ],
  "title": "AppBarCustomizeResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Validate access to the application bar editor; returns {available: true}. Only an interactive start toggles tray edit mode; programmatic calls never open dialogs
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "settings",
  "id": "ui.appBarCustomize",
  "label": "Customize App Bar...",
  "panel": "",
  "params": "Validate access to the application bar editor; returns {available: true}. Only an interactive start toggles tray edit mode; programmatic calls never open dialogs",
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
| [0.61.0](../../0.61.0/commands/ui.appBarCustomize.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/ui.appBarCustomize.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/ui.appBarCustomize.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/ui.appBarCustomize.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/ui.appBarCustomize.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/ui.appBarCustomize.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/ui.appBarCustomize.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/ui.appBarCustomize.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
