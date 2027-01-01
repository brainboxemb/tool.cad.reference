{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "timeline.move_to_group",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/timeline.move_to_group.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/timeline.move_to_group.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/timeline.move_to_group.json)

## Input JSON Schema

Move features, joints and folders into a timeline folder, or to the top level. They leave the folders they were in, and each folder must still hold one unbroken run of features. Features that are not next to the folder they go into move to its end, or to its start when they stand before it or the end would break a feature; they are then active or rolled back as the features there. Refused when a feature that worked would fail in both places. Features moved to the top level from the middle of a folder go right after that folder; refused when a feature that worked would fail there, or when an active one would end up behind the history marker. Give at least one of \`features\`, \`joints\` and \`groups\`. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` features ` | [` FeatureList `](#input-json-schema-type-featurelist) | No | Features to move, by id or name. Default: none. |  |
| ` group ` | [` FolderId `](#input-json-schema-type-folderid) \| ` null ` | No | The folder to move them into, by id. Default: the top level, also when \`null\`. |  |
| ` groups ` | [` FolderIds `](#input-json-schema-type-folderids) | No | Folders to move, by id. A folder can't go into itself or one of its own folders. Default: none. |  |
| ` joints ` | [` JointList `](#input-json-schema-type-jointlist) | No | Joints to move, by id or name. Default: none. |  |


### Structure: ` group `

- ` anyOf 1 ` — [` FolderId `](#input-json-schema-type-folderid)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FeatureList

` array ` of ([` FeatureRef `](#input-json-schema-type-featureref))

Features, each by id or name. minItems: ` 0 `; maxItems: ` 10000 `

- ` Array item ` — [` FeatureRef `](#input-json-schema-type-featureref)

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


#### Input JSON Schema type FolderId

` integer `

A timeline folder, by id. minimum: ` 0 `


#### Input JSON Schema type FolderIds

` array ` of (` integer `)

Timeline folder ids. maxItems: ` 10000 `

- ` Array item ` — ` integer `: minimum: ` 0 `

#### Input JSON Schema type JointList

` array ` of (` integer \| string `)

Joints, each by id or name. maxItems: ` 10000 `

- ` Array item ` — ` integer \| string `: minimum: ` 0 `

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
    "FolderId": {
      "description": "A timeline folder, by id.",
      "minimum": 0,
      "type": "integer"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "anyOf": [
    {
      "required": [
        "features"
      ]
    },
    {
      "required": [
        "joints"
      ]
    },
    {
      "required": [
        "groups"
      ]
    }
  ],
  "description": "Move features, joints and folders into a timeline folder, or to the top level. They leave the\nfolders they were in, and each folder must still hold one unbroken run of features. Features\nthat are not next to the folder they go into move to its end, or to its start when they stand\nbefore it or the end would break a feature; they are then active or rolled back as the features\nthere. Refused when a feature that worked would fail in both places. Features\nmoved to the top level from the middle of a folder go right after that folder; refused when a\nfeature that worked would fail there, or when an active one would end up behind the history\nmarker. Give at least one of `features`, `joints` and `groups`. One undo step.",
  "properties": {
    "features": {
      "$ref": "#/$defs/FeatureList",
      "description": "Features to move, by id or name. Default: none."
    },
    "group": {
      "anyOf": [
        {
          "$ref": "#/$defs/FolderId"
        },
        {
          "type": "null"
        }
      ],
      "description": "The folder to move them into, by id. Default: the top level, also when `null`."
    },
    "groups": {
      "$ref": "#/$defs/FolderIds",
      "description": "Folders to move, by id. A folder can't go into itself or one of its own folders. Default:\nnone."
    },
    "joints": {
      "$ref": "#/$defs/JointList",
      "description": "Joints to move, by id or name. Default: none."
    }
  },
  "title": "TimelineMoveToGroupParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.move\_to\_group\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` features ` | ` array ` of (` integer `) | Yes | The features moved, by id. |  |
| ` group ` | ` integer \| null ` | Yes | The folder they are in now, by id; \`null\` at the top level. | minimum: ` 0 `; format: ` "uint64" ` |
| ` groups ` | ` array ` of (` integer `) | Yes | The folders moved, by id. |  |
| ` joints ` | ` array ` of (` integer `) | Yes | The joints moved, by id. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` groups `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` joints `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.move_to_group` returns.",
  "properties": {
    "features": {
      "description": "The features moved, by id.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "group": {
      "description": "The folder they are in now, by id; `null` at the top level.",
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "groups": {
      "description": "The folders moved, by id.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "joints": {
      "description": "The joints moved, by id.",
      "items": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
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
    "features",
    "joints",
    "groups",
    "group"
  ],
  "title": "TimelineMovedToGroup",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
features?: [id|name], joints?: [id|name], groups?: [ids], group?: id (features that are not next to that folder move to its end, or to its start when they stand before it, when nothing breaks there, and are active or rolled back as the features there; omit or null to move to the timeline root; features from the middle of a folder then go right after that folder, refused when a feature that worked would fail, or when an active feature would end up behind the history marker)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "folder",
  "id": "timeline.move_to_group",
  "label": "Move to Folder",
  "panel": "",
  "params": "features?: [id|name], joints?: [id|name], groups?: [ids], group?: id (features that are not next to that folder move to its end, or to its start when they stand before it, when nothing breaks there, and are active or rolled back as the features there; omit or null to move to the timeline root; features from the middle of a folder then go right after that folder, refused when a feature that worked would fail, or when an active feature would end up behind the history marker)",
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
| 0.75.0 | metadata changed | input: modified |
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
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
