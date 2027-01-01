{
  "referenceBackend": "solidcraft",
  "referenceCategory": "named_selection",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "named_selection.rename",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/named_selection.rename.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/named_selection.rename.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/named_selection.rename.json)

## Input JSON Schema

Rename a named selection. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` name ` | ` string ` | Yes | The new name, 1 to 128 characters once surrounding spaces are cut; no other named selection may have it. |  |
| ` selection ` | ` string ` | Yes | The named selection, by name. |  |


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rename a named selection. One undo step.",
  "properties": {
    "name": {
      "description": "The new name, 1 to 128 characters once surrounding spaces are cut; no other named\nselection may have it.",
      "type": "string"
    },
    "selection": {
      "description": "The named selection, by name.",
      "type": "string"
    }
  },
  "required": [
    "selection",
    "name"
  ],
  "title": "SelectionRenameParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`named\_selection.rename\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` selection ` | ` string ` | Yes | Its name now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `named_selection.rename` returns.",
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
    "selection": {
      "description": "Its name now.",
      "type": "string"
    }
  },
  "required": [
    "selection"
  ],
  "title": "SelectionRenamed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
selection: name, name
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "named_selection.rename",
  "label": "Rename Named Selection",
  "panel": "",
  "params": "selection: name, name",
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
