{
  "referenceBackend": "solidcraft",
  "referenceCategory": "explode",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "explode.delete",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/explode.delete.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/explode.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/explode.delete.json)

## Input JSON Schema

Delete an exploded view. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` view ` | [` ViewRef `](#input-json-schema-type-viewref) | Yes | The view to delete, by id (a number) or name. |  |


### Referenced types

#### Input JSON Schema type ViewRef

` number \| string `

An exploded view's id (a number) or its name.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "ViewRef": {
      "description": "An exploded view's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Delete an exploded view. One undo step.",
  "properties": {
    "view": {
      "$ref": "#/$defs/ViewRef",
      "description": "The view to delete, by id (a number) or name."
    }
  },
  "required": [
    "view"
  ],
  "title": "ExplodeDeleteParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`explode.delete\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` string ` | Yes | The deleted view's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `explode.delete` returns.",
  "properties": {
    "deleted": {
      "description": "The deleted view's name.",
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
  "title": "ExplodeDeleted",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
view
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "explode.delete",
  "label": "Delete Exploded View",
  "panel": "",
  "params": "view",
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
| [0.57.0](../../0.57.0/commands/explode.delete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/explode.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/explode.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/explode.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/explode.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/explode.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/explode.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/explode.delete.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/explode.delete.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/explode.delete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/explode.delete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
