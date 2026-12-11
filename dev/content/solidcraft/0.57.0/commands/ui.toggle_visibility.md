{
  "referenceBackend": "solidcraft",
  "referenceCategory": "ui",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "ui.toggle_visibility",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/ui.toggle_visibility.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/ui.toggle_visibility.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/ui.toggle_visibility.json)

## Input JSON Schema

\`ui.toggle\_visibility\` takes nothing: it acts on the app's selection.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`ui.toggle_visibility` takes nothing: it acts on the app's selection.",
  "title": "ToggleVisibilityParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

Never produced: headless calls are refused, and the app acts on its own selection.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "Never produced: headless calls are refused, and the app acts on its own selection.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "title": "ToggleVisibilityResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
Show or hide what is selected in the app. Headless calls are refused without changing the design; browser.visibility takes explicit items
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "ui.toggle_visibility",
  "label": "Show/Hide Selection",
  "panel": "",
  "params": "Show or hide what is selected in the app. Headless calls are refused without changing the design; browser.visibility takes explicit items",
  "shortcut": "V",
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
| [0.61.0](../../0.61.0/commands/ui.toggle_visibility.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/ui.toggle_visibility.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/ui.toggle_visibility.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/ui.toggle_visibility.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/ui.toggle_visibility.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/ui.toggle_visibility.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/ui.toggle_visibility.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/ui.toggle_visibility.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/ui.toggle_visibility.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/ui.toggle_visibility.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/ui.toggle_visibility.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
