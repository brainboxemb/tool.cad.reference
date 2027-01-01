{
  "referenceBackend": "solidcraft",
  "referenceCategory": "named_selection",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "named_selection.delete",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/named_selection.delete.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/named_selection.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/named_selection.delete.json)

## Input JSON Schema

Delete a named selection; its items stay in the design. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` selection ` | ` string ` | Yes | The named selection, by name. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete a named selection; its items stay in the design. One undo step.",
  "properties": {
    "selection": {
      "description": "The named selection, by name.",
      "type": "string"
    }
  },
  "required": [
    "selection"
  ],
  "title": "SelectionDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`named\_selection.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` string ` | Yes | The name of the named selection that is gone. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `named_selection.delete` returns.",
  "properties": {
    "deleted": {
      "description": "The name of the named selection that is gone.",
      "type": "string"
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
    "deleted"
  ],
  "title": "SelectionDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
selection: name (its items stay in the design)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "named_selection.delete",
  "label": "Delete Named Selection",
  "panel": "",
  "params": "selection: name (its items stay in the design)",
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
