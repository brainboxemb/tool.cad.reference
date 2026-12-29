{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "timeline.move_many",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/timeline.move_many.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/timeline.move_many.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/timeline.move_many.json)

## Input JSON Schema

Move features and folders (with everything in them) to a place in the timeline and into a folder, together, as one block and one undo step. The block keeps the order its features had. Give at least one of \`features\` and \`groups\`. Refused when a feature that worked would fail, unless \`allow\_errors\` is true.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` active ` | ` boolean \| null ` | No | True: the moved features end up before the history marker. False: behind it. Other features keep their state. Default: the marker stays where it is. \`null\` is read as absent. |  |
| ` after ` | [` FeatureRef `](#input-json-schema-type-featureref) | No | The block goes right after this feature, by id or name, found in the timeline as it is when the command runs. It can't be a feature the call moves. |  |
| ` allow_errors ` | ` boolean \| null ` | No | True: make the move even when it breaks features that worked; they are listed in \`broken\`. Default: false, the move is refused. \`null\` is read as absent. |  |
| ` before ` | [` FeatureRef `](#input-json-schema-type-featureref) | No | The block goes right before this feature, as \`after\` reads it. |  |
| ` features ` | [` FeatureList `](#input-json-schema-type-featurelist) | No | Features to move, by id or name. Default: none. |  |
| ` group ` | [` FolderId `](#input-json-schema-type-folderid) \| ` null ` | No | The folder to move them into, by id. Default: the top level, also when \`null\`. |  |
| ` groups ` | [` FolderIds `](#input-json-schema-type-folderids) | No | Folders to move, by id, with their features and nested folders. A folder can't go into itself or one of its own folders. Default: none. |  |
| ` position ` | [` SlotNumber `](#input-json-schema-type-slotnumber) | No | Where the block goes: the insertion slot among the timeline's features, counted before the block is taken out. A number below 0 is 0, a fraction is cut to a whole number, and a number past the end is the end. Give exactly one of \`position\`, \`after\` and \`before\`. |  |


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

#### Input JSON Schema type SlotNumber

` number `

exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `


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
    "SlotNumber": {
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "allOf": [
    {
      "anyOf": [
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "after"
                ]
              },
              {
                "required": [
                  "before"
                ]
              }
            ]
          },
          "required": [
            "position"
          ]
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "position"
                ]
              },
              {
                "required": [
                  "before"
                ]
              }
            ]
          },
          "required": [
            "after"
          ]
        },
        {
          "not": {
            "anyOf": [
              {
                "required": [
                  "position"
                ]
              },
              {
                "required": [
                  "after"
                ]
              }
            ]
          },
          "required": [
            "before"
          ]
        }
      ]
    }
  ],
  "anyOf": [
    {
      "required": [
        "features"
      ]
    },
    {
      "required": [
        "groups"
      ]
    }
  ],
  "description": "Move features and folders (with everything in them) to a place in the timeline and into a\nfolder, together, as one block and one undo step. The block keeps the order its features had.\nGive at least one of `features` and `groups`. Refused when a feature that worked would fail,\nunless `allow_errors` is true.",
  "properties": {
    "active": {
      "description": "True: the moved features end up before the history marker. False: behind it. Other\nfeatures keep their state. Default: the marker stays where it is. `null` is read as\nabsent.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "after": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The block goes right after this feature, by id or name, found in the timeline as it is\nwhen the command runs. It can't be a feature the call moves."
    },
    "allow_errors": {
      "description": "True: make the move even when it breaks features that worked; they are listed in `broken`.\nDefault: false, the move is refused. `null` is read as absent.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "before": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The block goes right before this feature, as `after` reads it."
    },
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
      "description": "Folders to move, by id, with their features and nested folders. A folder can't go into\nitself or one of its own folders. Default: none."
    },
    "position": {
      "$ref": "#/$defs/SlotNumber",
      "description": "Where the block goes: the insertion slot among the timeline's features, counted before\nthe block is taken out. A number below 0 is 0, a fraction is cut to a whole number, and a\nnumber past the end is the end. Give exactly one of `position`, `after` and `before`."
    }
  },
  "title": "TimelineMoveManyParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.move\_many\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` features ` | ` array ` of (` integer `) | Yes | The features moved, by id, in the order they now have: those given and those of the folders, each once. |  |
| ` group ` | ` integer \| null ` | Yes | The folder they are in now, by id; \`null\` at the top level. | minimum: ` 0 `; format: ` "uint64" ` |
| ` groups ` | ` array ` of (` integer `) | Yes | The folders moved, by id. |  |
| ` position ` | ` integer ` | Yes | The slot asked for, as a whole number of at least 0, or the one \`after\` or \`before\` named. | minimum: ` 0 `; format: ` "uint" ` |
| ` broken ` | ` array \| null ` | No | With \`allow\_errors\`: the features the move broke; empty when it broke none. Absent otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of ([` ReplyWarning `](#output-json-schema-type-replywarning)) | No | The features whose warning the move gave, changed or ended, such as a joined wall left floating. The entries that are a text are about the design: a body kept as it was saved, or the pieces of a body to check. Absent when there is nothing to say. |  |


### Structure: ` broken `

- ` Array item ` — [` BrokenFeature `](#output-json-schema-type-brokenfeature)

### Structure: ` features `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` groups `

- ` Array item ` — ` integer `: minimum: ` 0 `; format: ` "uint64" `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — [` ReplyWarning `](#output-json-schema-type-replywarning)

### Referenced types

#### Output JSON Schema type BrokenFeature

` object `

A feature a move broke, which worked before.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails now. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ReplyWarning

[` WarnedFeature `](#output-json-schema-type-warnedfeature) \| ` string `

An entry of a reply's \`warnings\`.

- ` anyOf 1 ` — [` WarnedFeature `](#output-json-schema-type-warnedfeature): A feature whose warning is another one now, or ended. One that is not built now (suppressed, or after the history marker) is not listed.
- ` anyOf 2 ` — ` string `: A text about the design.

#### Output JSON Schema type WarnedFeature

` object `

A feature whose warning a change changed: its name and its warning now.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` warning ` | ` string \| null ` | Yes | Its warning after the change; \`null\` when the change ended the warning it had. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "BrokenFeature": {
      "description": "A feature a move broke, which worked before.",
      "properties": {
        "error": {
          "description": "Why it fails now.",
          "type": "string"
        },
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        }
      },
      "required": [
        "feature",
        "error"
      ],
      "type": "object"
    },
    "ReplyWarning": {
      "anyOf": [
        {
          "$ref": "#/$defs/WarnedFeature",
          "description": "A feature whose warning is another one now, or ended. One that is not built now\n(suppressed, or after the history marker) is not listed."
        },
        {
          "description": "A text about the design.",
          "type": "string"
        }
      ],
      "description": "An entry of a reply's `warnings`."
    },
    "WarnedFeature": {
      "description": "A feature whose warning a change changed: its name and its warning now.",
      "properties": {
        "feature": {
          "description": "The feature's name.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "warning": {
          "description": "Its warning after the change; `null` when the change ended the warning it had.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "feature",
        "warning"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.move_many` returns.",
  "properties": {
    "broken": {
      "description": "With `allow_errors`: the features the move broke; empty when it broke none. Absent\notherwise.",
      "items": {
        "$ref": "#/$defs/BrokenFeature"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "features": {
      "description": "The features moved, by id, in the order they now have: those given and those of the\nfolders, each once.",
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
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "position": {
      "description": "The slot asked for, as a whole number of at least 0, or the one `after` or `before` named.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "warnings": {
      "description": "The features whose warning the move gave, changed or ended, such as a joined wall left\nfloating. The entries that are a text are about the design: a body kept as it was saved, or the\npieces of a body to check. Absent when there is nothing to say.",
      "items": {
        "$ref": "#/$defs/ReplyWarning"
      },
      "type": "array"
    }
  },
  "required": [
    "features",
    "groups",
    "group",
    "position"
  ],
  "title": "TimelineMoved",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
features?: [id|name], groups?: [folder ids], group?: folder id, position: insertion slot | after: id|name | before: id|name (exactly one; a feature that does not move, found in the timeline as it is when the command runs), active?: bool (true = the moved contents end up before the history marker, false = behind it; other features keep their state); atomically changes folder membership and moves all selected contents as one block; refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke → warnings?: [{feature, warning}] (the features whose warning the move gave, changed or ended: the warning now, null when it ended)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "reorder",
  "id": "timeline.move_many",
  "label": "Move Timeline Items",
  "panel": "",
  "params": "features?: [id|name], groups?: [folder ids], group?: folder id, position: insertion slot | after: id|name | before: id|name (exactly one; a feature that does not move, found in the timeline as it is when the command runs), active?: bool (true = the moved contents end up before the history marker, false = behind it; other features keep their state); atomically changes folder membership and moves all selected contents as one block; refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke → warnings?: [{feature, warning}] (the features whose warning the move gave, changed or ended: the warning now, null when it ended)",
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
| 0.77.0 (current) | unchanged | unchanged |
| 0.76.0 | metadata changed | output: modified |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified, output: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
