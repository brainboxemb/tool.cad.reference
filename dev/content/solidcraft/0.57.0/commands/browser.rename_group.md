{
  "referenceBackend": "solidcraft",
  "referenceCategory": "browser",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "browser.rename_group",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/browser.rename_group.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/browser.rename_group.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/browser.rename_group.json)

## Input JSON Schema

Rename a Browser group. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | [` GroupId `](#input-json-schema-type-groupid) | Yes |  |  |
| ` name ` | [` NewName `](#input-json-schema-type-newname) | Yes | The new name, 1 to 128 characters once surrounding spaces are cut. |  |


### Referenced types

#### Input JSON Schema type GroupId

` integer `

A browser group's id (see \`browser.group\`). minimum: ` 0 `


#### Input JSON Schema type NewName

` string `

Text of 1 to 128 characters once surrounding spaces are cut.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "GroupId": {
      "description": "A browser group's id (see `browser.group`).",
      "minimum": 0,
      "type": "integer"
    },
    "NewName": {
      "description": "Text of 1 to 128 characters once surrounding spaces are cut.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rename a Browser group. One undo step.",
  "properties": {
    "group": {
      "$ref": "#/$defs/GroupId"
    },
    "name": {
      "$ref": "#/$defs/NewName",
      "description": "The new name, 1 to 128 characters once surrounding spaces are cut."
    }
  },
  "required": [
    "group",
    "name"
  ],
  "title": "BrowserRenameGroupParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`browser.rename\_group\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The name now, without surrounding spaces. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `browser.rename_group` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "group": {
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "The name now, without surrounding spaces.",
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
    "group",
    "name"
  ],
  "title": "BrowserGroupRenamed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
group: id, name
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "browser.rename_group",
  "label": "Rename Group",
  "panel": "",
  "params": "group: id, name",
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
| [0.61.0](../../0.61.0/commands/browser.rename_group.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/browser.rename_group.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/browser.rename_group.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/browser.rename_group.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/browser.rename_group.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/browser.rename_group.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/browser.rename_group.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/browser.rename_group.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/browser.rename_group.md) | unchanged | input: modified |
| [0.43.0](../../0.43.0/commands/browser.rename_group.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/browser.rename_group.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
