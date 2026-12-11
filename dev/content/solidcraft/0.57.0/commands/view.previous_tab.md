{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "view.previous_tab",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/view.previous_tab.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/view.previous_tab.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/view.previous_tab.json)

## Input JSON Schema

\`view.next\_tab\` and \`view.previous\_tab\` take no parameters (#8565).


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.next_tab` and `view.previous_tab` take no parameters (#8565).",
  "title": "TabStepParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.next\_tab\` and \`view.previous\_tab\` return. The window shows the design tab \`step\` places along the strip, going round at either end; the design is not changed and nothing is added to undo.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` step ` | ` integer ` | Yes | 1: the tab to the right; -1: the tab to the left. | minimum: ` -128 `; maximum: ` 127 `; format: ` "int8" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.next_tab` and `view.previous_tab` return. The window shows the design tab `step`\nplaces along the strip, going round at either end; the design is not changed and nothing is\nadded to undo.",
  "properties": {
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
    },
    "step": {
      "description": "1: the tab to the right; -1: the tab to the left.",
      "format": "int8",
      "maximum": 127,
      "minimum": -128,
      "type": "integer"
    }
  },
  "required": [
    "step"
  ],
  "title": "TabStep",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → step: -1; the window shows the design tab to the left of the shown one (before the first, the last); never edits the design or opens a dialog
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "chevron_right",
  "id": "view.previous_tab",
  "label": "Previous Tab",
  "panel": "",
  "params": "no parameters → step: -1; the window shows the design tab to the left of the shown one (before the first, the last); never edits the design or opens a dialog",
  "shortcut": "Ctrl+Shift+Tab",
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
| [0.61.0](../../0.61.0/commands/view.previous_tab.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.previous_tab.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.previous_tab.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.previous_tab.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.previous_tab.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.previous_tab.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.previous_tab.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.previous_tab.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.previous_tab.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.previous_tab.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.previous_tab.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
