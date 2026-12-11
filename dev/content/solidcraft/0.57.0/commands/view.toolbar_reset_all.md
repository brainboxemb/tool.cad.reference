{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "view.toolbar_reset_all",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/view.toolbar_reset_all.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/view.toolbar_reset_all.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/view.toolbar_reset_all.json)

## Input JSON Schema

\`view.toolbar\_reset\_all\`: put every toolbar tab's buttons back to their defaults (#11471). It takes no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.toolbar_reset_all`: put every toolbar tab's buttons back to their defaults (#11471).\nIt takes no parameters.",
  "title": "ToolbarResetAllParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.toolbar\_reset\_all\` returns: nothing to report. The window resets its toolbar customisation; the design is not changed and nothing is added to undo.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.toolbar_reset_all` returns: nothing to report. The window resets its toolbar\ncustomisation; the design is not changed and nothing is added to undo.",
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
    }
  },
  "title": "ToolbarResetAll",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
{} → {}; put the buttons of every toolbar tab back to their defaults (window setting; hidden tabs stay hidden); never asks
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "restore",
  "id": "view.toolbar_reset_all",
  "label": "Reset All Toolbar Tabs",
  "panel": "",
  "params": "{} → {}; put the buttons of every toolbar tab back to their defaults (window setting; hidden tabs stay hidden); never asks",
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
| [0.61.0](../../0.61.0/commands/view.toolbar_reset_all.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.toolbar_reset_all.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.toolbar_reset_all.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.toolbar_reset_all.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.toolbar_reset_all.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.toolbar_reset_all.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.toolbar_reset_all.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.toolbar_reset_all.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
