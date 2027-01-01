{
  "referenceBackend": "solidcraft",
  "referenceCategory": "named_selection",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "named_selection.save",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/named_selection.save.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/named_selection.save.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/named_selection.save.json)

## Input JSON Schema

Keep a selection under a name: the items given, or what is selected now. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` items ` | ` array \| null ` | No | The items, as \`select.set\` takes them. Default: the current selection. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The name, at most 128 characters once surrounding spaces are cut; no other named selection may have it. Default: "Selection", the next number, and what it holds ("Selection1 – 3 components, 2 bodies"). | default: ` null ` |


### Structure: ` items `

- ` Array item ` — ` any `

### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Keep a selection under a name: the items given, or what is selected now. One undo step.",
  "properties": {
    "items": {
      "default": null,
      "description": "The items, as `select.set` takes them. Default: the current selection.",
      "items": true,
      "type": [
        "array",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The name, at most 128 characters once surrounding spaces are cut; no other named selection\nmay have it. Default: \"Selection\", the next number, and what it holds (\"Selection1 – 3\ncomponents, 2 bodies\").",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "SelectionSaveParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`named\_selection.save\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes | How many items it holds. | minimum: ` 0 `; format: ` "uint" ` |
| ` selection ` | ` string ` | Yes | The name the selection was kept under. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `named_selection.save` returns.",
  "properties": {
    "count": {
      "description": "How many items it holds.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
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
    },
    "selection": {
      "description": "The name the selection was kept under.",
      "type": "string"
    }
  },
  "required": [
    "selection",
    "count"
  ],
  "title": "SelectionSaved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name?; items?: [as select.set takes them] (default: the current selection) → {selection, count}
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "named_selection.save",
  "label": "Save Named Selection",
  "panel": "",
  "params": "name?; items?: [as select.set takes them] (default: the current selection) → {selection, count}",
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
