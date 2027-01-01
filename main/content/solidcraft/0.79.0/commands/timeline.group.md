{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "timeline.group",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/timeline.group.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/timeline.group.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/timeline.group.json)

## Input JSON Schema

Make a new timeline folder holding features, joints and other folders, inside another folder or at the top level. Features that are all in one folder get theirs inside that folder. The features and joints leave any other folder they were in. Each folder must hold one unbroken run of features, so the features given must be next to each other in the history. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` features ` | [` FeatureList `](#input-json-schema-type-featurelist) | No | Features to put in the folder, by id or name. Default: none. |  |
| ` groups ` | [` FolderIds `](#input-json-schema-type-folderids) | No | Folders to move into the new one, by id. Default: none. |  |
| ` joints ` | [` JointList `](#input-json-schema-type-jointlist) | No | Joints to put in the folder, by id or name. Default: none. |  |
| ` name ` | [` FolderName `](#input-json-schema-type-foldername) \| ` null ` | No | The folder's name. Default: \`Folder\` and the number of folders there will be. |  |
| ` parent ` | [` ParentFolder `](#input-json-schema-type-parentfolder) \| ` null ` | No | The folder to put the new one in, by id; \`null\` is the top level. Default: the innermost folder that already holds all of \`features\` and \`groups\`, or the top level when none does. |  |


### Structure: ` name `

- ` anyOf 1 ` — [` FolderName `](#input-json-schema-type-foldername)
- ` anyOf 2 ` — ` null `

### Structure: ` parent `

- ` anyOf 1 ` — [` ParentFolder `](#input-json-schema-type-parentfolder)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FeatureList

` array ` of ([` FeatureRef `](#input-json-schema-type-featureref))

Features, each by id or name. minItems: ` 0 `; maxItems: ` 10000 `

- ` Array item ` — [` FeatureRef `](#input-json-schema-type-featureref)

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


#### Input JSON Schema type FolderIds

` array ` of (` integer `)

Timeline folder ids. maxItems: ` 10000 `

- ` Array item ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type FolderName

` string `

Text at most 128 characters long once the whitespace around it is trimmed. Blank text means the default name. Anything but text is read as no name.


#### Input JSON Schema type JointList

` array ` of (` integer \| string `)

Joints, each by id or name. maxItems: ` 10000 `

- ` Array item ` — ` integer \| string `: minimum: ` 0 `

#### Input JSON Schema type ParentFolder

` integer `

A timeline folder, by id. minimum: ` 0 `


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
  "description": "Make a new timeline folder holding features, joints and other folders, inside another folder\nor at the top level. Features that are all in one folder get theirs inside that folder. The\nfeatures and joints leave any other folder they were in. Each folder must hold one unbroken\nrun of features, so the features given must be next to each other in the history. One undo step.",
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
      "description": "The folder to put the new one in, by id; `null` is the top level. Default: the innermost\nfolder that already holds all of `features` and `groups`, or the top level when none does."
    }
  },
  "title": "TimelineGroupParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.group\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` group ` | ` integer ` | Yes | The new folder, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` groups ` | ` array ` of (` integer `) | Yes | The folders moved into it, by id. |  |
| ` name ` | ` string ` | Yes | Its name, without the whitespace around it. |  |
| ` parent ` | ` integer \| null ` | Yes | The folder it is in, by id; \`null\` at the top level. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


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
name?; features?: [id|name]; joints?: [id|name]; groups?: [folder ids]; parent?: folder id (left out: the innermost folder that already holds all the features and groups given, else the top level; null: the top level) (features and joints leave any other timeline folder)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "folder",
  "id": "timeline.group",
  "label": "New Folder",
  "panel": "",
  "params": "name?; features?: [id|name]; joints?: [id|name]; groups?: [folder ids]; parent?: folder id (left out: the innermost folder that already holds all the features and groups given, else the top level; null: the top level) (features and joints leave any other timeline folder)",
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
| 0.75.0 | metadata changed | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
