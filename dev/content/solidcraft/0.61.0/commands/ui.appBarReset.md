{
  "referenceBackend": "solidcraft",
  "referenceCategory": "ui",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "ui.appBarReset",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/ui.appBarReset.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/ui.appBarReset.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/ui.appBarReset.json)

## Input JSON Schema

Reset the connected app's saved application bar. No design or parameters are needed.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Reset the connected app's saved application bar. No design or parameters are needed.",
  "title": "AppBarResetParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Validated reset request; the connected app applies it to its toolbar preferences.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` reset ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Validated reset request; the connected app applies it to its toolbar preferences.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "reset": {
      "type": "boolean"
    }
  },
  "required": [
    "reset"
  ],
  "title": "AppBarResetResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Reset the saved application bar layout in the connected app; returns {reset: true}. Headless sessions validate the request only; no dialog or design change
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "restore",
  "id": "ui.appBarReset",
  "label": "Reset App Bar",
  "panel": "",
  "params": "Reset the saved application bar layout in the connected app; returns {reset: true}. Headless sessions validate the request only; no dialog or design change",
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
| [0.57.0](../../0.57.0/commands/ui.appBarReset.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/ui.appBarReset.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/ui.appBarReset.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/ui.appBarReset.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/ui.appBarReset.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/ui.appBarReset.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/ui.appBarReset.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/ui.appBarReset.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
