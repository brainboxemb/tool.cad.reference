{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "timeline.rename_group",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/timeline.rename_group.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/timeline.rename_group.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/timeline.rename_group.json)

## Input JSON Schema

Rename a timeline folder (the one that holds features and joints).

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | [` FolderId `](#input-json-schema-type-folderid) | Yes | The folder, by id. |  |
| ` name ` | [` NewName `](#input-json-schema-type-newname) | Yes | The new name. |  |


### Referenced types

#### Input JSON Schema type FolderId

` integer `

A timeline folder, by id. minimum: ` 0 `


#### Input JSON Schema type NewName

` string `

Text with something in it besides whitespace, at most 128 characters long once the whitespace around it is trimmed. pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FolderId": {
      "description": "A timeline folder, by id.",
      "minimum": 0,
      "type": "integer"
    },
    "NewName": {
      "description": "Text with something in it besides whitespace, at most 128 characters long once the whitespace around it is trimmed.",
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rename a timeline folder (the one that holds features and joints).",
  "properties": {
    "group": {
      "$ref": "#/$defs/FolderId",
      "description": "The folder, by id."
    },
    "name": {
      "$ref": "#/$defs/NewName",
      "description": "The new name."
    }
  },
  "required": [
    "group",
    "name"
  ],
  "title": "TimelineRenameGroupParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.rename\_group\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | ` integer ` | Yes | The folder, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name now, without the whitespace around it. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.rename_group` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "group": {
      "description": "The folder, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "name": {
      "description": "Its name now, without the whitespace around it.",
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
  "title": "TimelineGroupRenamed",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
group: id, name (renames the folder holding features and joints)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rename",
  "id": "timeline.rename_group",
  "label": "Rename Feature Folder",
  "panel": "",
  "params": "group: id, name (renames the folder holding features and joints)",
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
| [0.61.0](../../0.61.0/commands/timeline.rename_group.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/timeline.rename_group.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/timeline.rename_group.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/timeline.rename_group.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/timeline.rename_group.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/timeline.rename_group.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/timeline.rename_group.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/timeline.rename_group.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/timeline.rename_group.md) | unchanged | input: modified |
| [0.43.0](../../0.43.0/commands/timeline.rename_group.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/timeline.rename_group.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
