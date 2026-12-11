{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.origin_axes_across_view",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.origin_axes_across_view.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.origin_axes_across_view.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.origin_axes_across_view.json)

## Input JSON Schema

Show long origin axes across the viewport, or keep the short axes. An application preference only: not saved with the design, not an undo step, and never opens a dialog.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes | True extends the axes across the view, false keeps the short axes. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show long origin axes across the viewport, or keep the short axes. An application\npreference only: not saved with the design, not an undo step, and never opens a dialog.",
  "properties": {
    "enabled": {
      "description": "True extends the axes across the view, false keeps the short axes.",
      "type": "boolean"
    }
  },
  "required": [
    "enabled"
  ],
  "title": "OriginAxesAcrossViewParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

The accepted origin-axis display setting, applied by the app.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` enabled ` | ` boolean ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "The accepted origin-axis display setting, applied by the app.",
  "properties": {
    "enabled": {
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "enabled"
  ],
  "title": "OriginAxesAcrossViewResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
enabled: bool → enabled; extend the origin axes across the view, or keep the short axes when false; display only, never opens a dialog
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "origin",
  "id": "view.origin_axes_across_view",
  "label": "Origin Axes Across the Whole View",
  "panel": "",
  "params": "enabled: bool → enabled; extend the origin axes across the view, or keep the short axes when false; display only, never opens a dialog",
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
| [0.57.0](../../0.57.0/commands/view.origin_axes_across_view.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.origin_axes_across_view.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.origin_axes_across_view.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.origin_axes_across_view.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.origin_axes_across_view.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.origin_axes_across_view.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.origin_axes_across_view.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.origin_axes_across_view.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.origin_axes_across_view.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.origin_axes_across_view.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.origin_axes_across_view.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
