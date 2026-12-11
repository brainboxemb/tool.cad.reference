{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "view.navigation_bar",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/view.navigation_bar.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/view.navigation_bar.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/view.navigation_bar.json)

## Input JSON Schema

Show or hide the navigation bar. A window setting the app keeps, not saved with the design; the same optional flag as the other viewport toggles, under the key this command uses.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` visible ` | ` boolean ` | No | True shows the bar, false hides it; omitted toggles it. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Show or hide the navigation bar. A window setting the app keeps, not saved with the design; the\nsame optional flag as the other viewport toggles, under the key this command uses.",
  "properties": {
    "visible": {
      "description": "True shows the bar, false hides it; omitted toggles it.",
      "type": "boolean"
    }
  },
  "title": "NavigationBarParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.navigation\_bar\` answers: the flag it was given, and nothing when the call asked for a toggle.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` visible ` | ` boolean \| null ` | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.navigation_bar` answers: the flag it was given, and nothing when the call asked for\na toggle.",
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
    "visible": {
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "NavigationBarResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
visible?: bool (omitted: toggle) → visible?; show the navigation bar (window setting)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "pan",
  "id": "view.navigation_bar",
  "label": "Navigation Bar",
  "panel": "",
  "params": "visible?: bool (omitted: toggle) → visible?; show the navigation bar (window setting)",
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
| [0.61.0](../../0.61.0/commands/view.navigation_bar.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.navigation_bar.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.navigation_bar.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.navigation_bar.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.navigation_bar.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.navigation_bar.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.navigation_bar.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.navigation_bar.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.navigation_bar.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.navigation_bar.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.navigation_bar.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
