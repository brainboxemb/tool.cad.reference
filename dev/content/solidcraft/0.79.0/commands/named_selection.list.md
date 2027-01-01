{
  "referenceBackend": "solidcraft",
  "referenceCategory": "named_selection",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "named_selection.list",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/named_selection.list.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/named_selection.list.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/named_selection.list.json)

## Input JSON Schema

\`named\_selection.list\` takes no parameters.


### Exact Input JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "`named_selection.list` takes no parameters.",
  "title": "SelectionListParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`named\_selection.list\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` selections ` | ` array ` of ([` SelectionEntry `](#output-json-schema-type-selectionentry)) | Yes | The design's named selections, in the order they were made. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` selections `

- ` Array item ` — [` SelectionEntry `](#output-json-schema-type-selectionentry)

### Referenced types

#### Output JSON Schema type SelectionEntry

` object `

A named selection, as \`named\_selection.list\` gives it.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` items ` | ` array<any> ` | Yes | Its items, as \`select.set\` takes them. |  |
| ` name ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` generated ` | ` boolean ` | No | Whether SolidCraft made the name (then it follows an update); left out when not. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "SelectionEntry": {
      "description": "A named selection, as `named_selection.list` gives it.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "generated": {
          "description": "Whether SolidCraft made the name (then it follows an update); left out when not.",
          "type": "boolean"
        },
        "items": {
          "description": "Its items, as `select.set` takes them.",
          "items": true,
          "type": "array"
        },
        "name": {
          "type": "string"
        }
      },
      "required": [
        "name",
        "items"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `named_selection.list` returns.",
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
    "selections": {
      "description": "The design's named selections, in the order they were made.",
      "items": {
        "$ref": "#/$defs/SelectionEntry"
      },
      "type": "array"
    }
  },
  "required": [
    "selections"
  ],
  "title": "SelectionListResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
no parameters → selections: [{name, items: [as select.set takes them], generated?}], the design's named selections in the order they were made. Read-only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "list",
  "id": "named_selection.list",
  "label": "List Named Selections",
  "panel": "",
  "params": "no parameters → selections: [{name, items: [as select.set takes them], generated?}], the design's named selections in the order they were made. Read-only",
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
