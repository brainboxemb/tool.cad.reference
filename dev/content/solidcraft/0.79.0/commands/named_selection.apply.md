{
  "referenceBackend": "solidcraft",
  "referenceCategory": "named_selection",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "named_selection.apply",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/named_selection.apply.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/named_selection.apply.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/named_selection.apply.json)

## Input JSON Schema

Select a named selection's items again, in place of the current selection. Items that no longer exist are skipped. Not an undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` selection ` | ` string ` | Yes | The named selection, by name. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Select a named selection's items again, in place of the current selection. Items that no\nlonger exist are skipped. Not an undo step.",
  "properties": {
    "selection": {
      "description": "The named selection, by name.",
      "type": "string"
    }
  },
  "required": [
    "selection"
  ],
  "title": "SelectionApplyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`named\_selection.apply\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` selected ` | ` integer ` | Yes | How many items are selected now. | minimum: ` 0 `; format: ` "uint" ` |
| ` selection ` | ` string ` | Yes |  |  |
| ` skipped ` | ` integer ` | Yes | How many of its items no longer exist and were skipped. | minimum: ` 0 `; format: ` "uint" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `named_selection.apply` returns.",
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
    "selected": {
      "description": "How many items are selected now.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "selection": {
      "type": "string"
    },
    "skipped": {
      "description": "How many of its items no longer exist and were skipped.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "selection",
    "selected",
    "skipped"
  ],
  "title": "SelectionApplied",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
selection: name → {selected, skipped}: its items become the selection; items that no longer exist are skipped
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "named_selection.apply",
  "label": "Select Named Selection",
  "panel": "",
  "params": "selection: name → {selected, skipped}: its items become the selection; items that no longer exist are skipped",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
