{
  "referenceBackend": "solidcraft",
  "referenceCategory": "ui",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "ui.dialog_ok",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/ui.dialog_ok.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/ui.dialog_ok.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/ui.dialog_ok.json)

## Input JSON Schema

\`ui.dialog\_ok\` takes nothing: it runs OK in the app's open dialog.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`ui.dialog_ok` takes nothing: it runs OK in the app's open dialog.",
  "title": "DialogOkParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Never produced: headless calls are refused, and the app runs OK in its own dialog.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Never produced: headless calls are refused, and the app runs OK in its own dialog.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "title": "DialogOkResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Runs OK in the feature dialog open in the app, as Enter does; bind it to a key in Preferences. Only the app has a dialog: called here it is refused, and changes nothing
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "finish",
  "id": "ui.dialog_ok",
  "label": "Dialog OK",
  "panel": "",
  "params": "Runs OK in the feature dialog open in the app, as Enter does; bind it to a key in Preferences. Only the app has a dialog: called here it is refused, and changes nothing",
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
| [0.57.0](../../0.57.0/commands/ui.dialog_ok.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/ui.dialog_ok.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/ui.dialog_ok.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/ui.dialog_ok.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/ui.dialog_ok.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/ui.dialog_ok.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/ui.dialog_ok.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/ui.dialog_ok.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/ui.dialog_ok.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
