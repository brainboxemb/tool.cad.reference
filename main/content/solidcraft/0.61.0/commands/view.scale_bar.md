{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.scale_bar",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.scale_bar.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.scale_bar.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.scale_bar.json)

## Input JSON Schema

Show or hide the scale bar in the view's bottom left corner: a bar and the round length it stands for in the design's units, at the view's centre in perspective (#375). An application preference only: not saved with the design, not an undo step, and never opens a dialog.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes | True shows the scale bar, false hides it. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show or hide the scale bar in the view's bottom left corner: a bar and the round length it\nstands for in the design's units, at the view's centre in perspective (#375). An application\npreference only: not saved with the design, not an undo step, and never opens a dialog.",
  "properties": {
    "enabled": {
      "description": "True shows the scale bar, false hides it.",
      "type": "boolean"
    }
  },
  "required": [
    "enabled"
  ],
  "title": "ScaleBarParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The accepted scale bar setting, applied by the app.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes | Whether the scale bar is shown now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The accepted scale bar setting, applied by the app.",
  "properties": {
    "enabled": {
      "description": "Whether the scale bar is shown now.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "enabled"
  ],
  "title": "ScaleBarResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
enabled: bool → enabled; show a bar in the view's bottom left corner and the round length it stands for in the design's units (at the view's centre in perspective), or hide it when false; display only, never opens a dialog
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "measure",
  "id": "view.scale_bar",
  "label": "Scale Bar",
  "panel": "",
  "params": "enabled: bool → enabled; show a bar in the view's bottom left corner and the round length it stands for in the design's units (at the view's centre in perspective), or hide it when false; display only, never opens a dialog",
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
| [0.57.0](../../0.57.0/commands/view.scale_bar.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.scale_bar.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.scale_bar.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.scale_bar.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.scale_bar.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.scale_bar.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
