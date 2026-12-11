{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "view.delete",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/view.delete.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/view.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/view.delete.json)

## Input JSON Schema

Delete a named view. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` view ` | [` ViewKey `](#input-json-schema-type-viewkey) | Yes | The view to delete, by name. |  |


### Referenced types

#### Input JSON Schema type ViewKey

` string `

A named view's name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ViewKey": {
      "description": "A named view's name.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete a named view. One undo step.",
  "properties": {
    "view": {
      "$ref": "#/$defs/ViewKey",
      "description": "The view to delete, by name."
    }
  },
  "required": [
    "view"
  ],
  "title": "ViewDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`view.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` string ` | Yes | The name of the view that is gone. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `view.delete` returns.",
  "properties": {
    "deleted": {
      "description": "The name of the view that is gone.",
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
  "title": "ViewDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view: name
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "view.delete",
  "label": "Delete Named View",
  "panel": "",
  "params": "view: name",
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
| [0.57.0](../../0.57.0/commands/view.delete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.delete.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.delete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.delete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
