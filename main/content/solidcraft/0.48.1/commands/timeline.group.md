{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.48.1",
  "title": "timeline.group",
  "type": "reference",
  "url": "/solidcraft/0.48.1/commands/timeline.group.html"
}

New Feature Folder

[Registry JSON](../../../../solidcraft/0.48.1/commands/timeline.group.json)

[Exact engine.describe JSON](../../../../solidcraft/0.48.1/describe/timeline.group.json)

## Input JSON Schema

Make a new timeline folder holding features, joints and other folders, inside another folder or at the top level. The features and joints leave any other folder they were in. Each folder must hold one unbroken run of features, so the features given must be next to each other in the history. One undo step.

| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` features ` | ` FeatureList ` | No | Features to put in the folder, by id or name. Default: none. |
| ` groups ` | ` FolderIds ` | No | Folders to move into the new one, by id. Default: none. |
| ` joints ` | ` JointList ` | No | Joints to put in the folder, by id or name. Default: none. |
| ` name ` | ` FolderName \| null ` | No | The folder's name. Default: \`Folder\` and the number of folders there will be. |
| ` parent ` | ` ParentFolder \| null ` | No | The folder to put the new one in, by id. Default: the top level. \`null\` is read as absent. |


### Structure: ` name `

- ` anyOf 1 ` — ` FolderName `
- ` anyOf 2 ` — ` null `

### Structure: ` parent `

- ` anyOf 1 ` — ` ParentFolder `
- ` anyOf 2 ` — ` null `

### Referenced types

#### ` FeatureList `

` array<FeatureRef> `

Features, each by id or name.; minItems: ` 0 `; maxItems: ` 10000 `

- ` Array item ` — ` FeatureRef `

#### ` FeatureRef `

` integer \| string `

A feature by id (a whole number) or by name.; minimum: ` 0 `


#### ` FolderIds `

` array<integer> `

Timeline folder ids.; maxItems: ` 10000 `

- ` Array item ` — ` integer `: minimum: ` 0 `

#### ` FolderName `

` string `

Text at most 128 characters long once the whitespace around it is trimmed. Blank text means the default name. Anything but text is read as no name.


#### ` JointList `

` array<integer \| string> `

Joints, each by id or name.; maxItems: ` 10000 `

- ` Array item ` — ` integer \| string `: minimum: ` 0 `

#### ` ParentFolder `

` integer `

A timeline folder, by id.; minimum: ` 0 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FeatureList": {
      "description": "Features, each by id or name.",
      "items": {
        "$ref": "#/$defs/FeatureRef"
      },
      "maxItems": 10000,
      "minItems": 0,
      "type": "array"
    },
    "FeatureRef": {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    },
    "FolderIds": {
      "description": "Timeline folder ids.",
      "items": {
        "minimum": 0,
        "type": "integer"
      },
      "maxItems": 10000,
      "type": "array"
    },
    "FolderName": {
      "description": "Text at most 128 characters long once the whitespace around it is trimmed. Blank text means the default name. Anything but text is read as no name.",
      "type": "string"
    },
    "JointList": {
      "description": "Joints, each by id or name.",
      "items": {
        "minimum": 0,
        "type": [
          "integer",
          "string"
        ]
      },
      "maxItems": 10000,
      "type": "array"
    },
    "ParentFolder": {
      "description": "A timeline folder, by id.",
      "minimum": 0,
      "type": "integer"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make a new timeline folder holding features, joints and other folders, inside another folder\nor at the top level. The features and joints leave any other folder they were in. Each folder\nmust hold one unbroken run of features, so the features given must be next to each other in\nthe history. One undo step.",
  "properties": {
    "features": {
      "$ref": "#/$defs/FeatureList",
      "description": "Features to put in the folder, by id or name. Default: none."
    },
    "groups": {
      "$ref": "#/$defs/FolderIds",
      "description": "Folders to move into the new one, by id. Default: none."
    },
    "joints": {
      "$ref": "#/$defs/JointList",
      "description": "Joints to put in the folder, by id or name. Default: none."
    },
    "name": {
      "anyOf": [
        {
          "$ref": "#/$defs/FolderName"
        },
        {
          "type": "null"
        }
      ],
      "description": "The folder's name. Default: `Folder` and the number of folders there will be."
    },
    "parent": {
      "anyOf": [
        {
          "$ref": "#/$defs/ParentFolder"
        },
        {
          "type": "null"
        }
      ],
      "description": "The folder to put the new one in, by id. Default: the top level. `null` is read as absent."
    }
  },
  "title": "TimelineGroupParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.group\` returns.

| Field | Type | Required here | Description / constraints |
| --- | --- | --- | --- |
| ` group ` | ` integer ` | Yes | The new folder, by id.; minimum: ` 0 `; format: ` "uint64" ` |
| ` groups ` | ` array<integer> ` | Yes | The folders moved into it, by id. |
| ` name ` | ` string ` | Yes | Its name, without the whitespace around it. |
| ` parent ` | ` integer \| null ` | Yes | The folder it is in, by id; \`null\` at the top level.; minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |
| ` param_warnings ` | ` array<string> ` | No | In the warn parameter-check mode: what the call's parameters got wrong. |


### Structure: ` groups `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.group` returns.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "group": {
      "description": "The new folder, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "groups": {
      "description": "The folders moved into it, by id.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "name": {
      "description": "Its name, without the whitespace around it.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "parent": {
      "description": "The folder it is in, by id; `null` at the top level.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    }
  },
  "required": [
    "group",
    "name",
    "parent",
    "groups"
  ],
  "title": "TimelineGroupMade",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
name?; features?: [id|name]; joints?: [id|name]; groups?: [folder ids]; parent?: folder id (features and joints leave any other timeline folder)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "folder",
  "id": "timeline.group",
  "label": "New Feature Folder",
  "panel": "",
  "params": "name?; features?: [id|name]; joints?: [id|name]; groups?: [folder ids]; parent?: folder id (features and joints leave any other timeline folder)",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.50.0](../../0.50.0/commands/timeline.group.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/timeline.group.md) | unchanged | unchanged |
| 0.48.1 (current) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/timeline.group.md) | unchanged | input: modified |
| [0.43.0](../../0.43.0/commands/timeline.group.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/timeline.group.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
