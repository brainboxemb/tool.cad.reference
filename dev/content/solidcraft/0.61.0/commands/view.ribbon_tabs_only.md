{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.ribbon_tabs_only",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.ribbon_tabs_only.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.ribbon_tabs_only.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.ribbon_tabs_only.json)

## Input JSON Schema

\`view.ribbon\_tabs\_only\`: fold the ribbon to its tab row, or show it whole (#10112).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` on ` | ` boolean \| null ` | No | True folds the ribbon to its tab row, false shows it whole; omitted switches between the two. | default: ` null ` |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`view.ribbon_tabs_only`: fold the ribbon to its tab row, or show it whole (#10112).",
  "properties": {
    "on": {
      "default": null,
      "description": "True folds the ribbon to its tab row, false shows it whole; omitted switches between the two.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "title": "RibbonTabsOnlyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.ribbon\_tabs\_only\` returns: the request echoed. The window applies it to its preference; the design is not changed and nothing is added to undo.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` on ` | ` boolean \| null ` | No | The requested state; absent when the call asked to switch. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.ribbon_tabs_only` returns: the request echoed. The window applies it to its\npreference; the design is not changed and nothing is added to undo.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "on": {
      "description": "The requested state; absent when the call asked to switch.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "title": "RibbonTabsOnly",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
on?: bool (omitted: switch) → on?; fold the ribbon to its tab row, a tab click shows its panels over the view (window setting)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "chevron",
  "id": "view.ribbon_tabs_only",
  "label": "Ribbon Tabs Only",
  "panel": "",
  "params": "on?: bool (omitted: switch) → on?; fold the ribbon to its tab row, a tab click shows its panels over the view (window setting)",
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
| [0.57.0](../../0.57.0/commands/view.ribbon_tabs_only.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.ribbon_tabs_only.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.ribbon_tabs_only.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.ribbon_tabs_only.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.ribbon_tabs_only.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.ribbon_tabs_only.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.ribbon_tabs_only.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.ribbon_tabs_only.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.ribbon_tabs_only.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.ribbon_tabs_only.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.ribbon_tabs_only.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
