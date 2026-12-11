{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "component.hide_history",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/component.hide_history.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/component.hide_history.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/component.hide_history.json)

## Input JSON Schema

Keep a component's features in the design but out of the History bar (\`component.hide\_history\`), or put them back (\`component.show\_history\`). A component inside one that is hidden is left out of the bar too; the design itself never is, and its features always show.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | [` ComponentRef `](#input-json-schema-type-componentref) | Yes | The component, by id or name. |  |


### Referenced types

#### Input JSON Schema type ComponentRef

` number \| string `

A component's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ComponentRef": {
      "description": "A component's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Keep a component's features in the design but out of the History bar (`component.hide_history`),\nor put them back (`component.show_history`). A component inside one that is hidden is left out of\nthe bar too; the design itself never is, and its features always show.",
  "properties": {
    "component": {
      "$ref": "#/$defs/ComponentRef",
      "description": "The component, by id or name."
    }
  },
  "required": [
    "component"
  ],
  "title": "HistoryVisibilityParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What both commands return: the component they changed and how its history sits now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` component ` | ` integer ` | Yes | The component, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` history_hidden ` | ` boolean ` | Yes | Whether its features are left out of the History bar now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What both commands return: the component they changed and how its history sits now.",
  "properties": {
    "component": {
      "description": "The component, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "history_hidden": {
      "description": "Whether its features are left out of the History bar now.",
      "type": "boolean"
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
    "component",
    "history_hidden"
  ],
  "title": "HistoryVisibilityResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
component: id or name; keeps the component's features in the design but leaves them out of the History bar (#10393)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "eye",
  "id": "component.hide_history",
  "label": "Hide Component History",
  "panel": "",
  "params": "component: id or name; keeps the component's features in the design but leaves them out of the History bar (#10393)",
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
| [0.57.0](../../0.57.0/commands/component.hide_history.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.hide_history.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.hide_history.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.hide_history.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.hide_history.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.hide_history.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.hide_history.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/component.hide_history.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/component.hide_history.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.hide_history.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.hide_history.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
