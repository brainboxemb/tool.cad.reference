{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "timeline.move_many",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/timeline.move_many.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/timeline.move_many.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/timeline.move_many.json)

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
| ` failing_joints ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | No | Joints and mates that solved before and cannot now (the face, edge or origin they hold went), with why, as \`joint.solve\` lists them in \`errors\`. They stay in the design. Absent when there are none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warnings ` | ` array ` of ([` ReplyWarning `](#output-json-schema-type-replywarning)) | No | The features whose warning the move gave, changed or ended, such as a joined wall left floating. The entries that are a text are about the design: a body kept as it was saved, or the pieces of a body to check. Absent when there is nothing to say. |  |


### Structure: ` broken `

- ` Array item ` — [` BrokenFeature `](#output-json-schema-type-brokenfeature)

### Structure: ` failing_joints `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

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


#### Output JSON Schema type ConflictJoint

` object `

A joint of a conflicting loop.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ConflictKind

` "both_parts_held" ` \| ` "over_constrained_loop" ` \| ` "loop_cannot_stay_closed" `

What a conflict is.

- ` oneOf 1 ` — ` "both_parts_held" `: The joint joins two held parts (grounded, or the root): nothing can move to close it.
- ` oneOf 2 ` — ` "over_constrained_loop" `: The joint closes a loop of joints that places its parts elsewhere: the loop is over-constrained.
- ` oneOf 3 ` — ` "loop_cannot_stay_closed" `: The loop meets at the values but would have to come apart on the way to them.

#### Output JSON Schema type ConflictOccurrence

` object `

An occurrence of a conflicting loop.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` id ` | ` integer ` | Yes | The occurrence, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | Its name (\`root\` for the root). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type ConflictOrigin

` object `

An origin of a conflicting loop's joint, with the persistent names it holds.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint the origin belongs to, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrence ` | ` integer ` | Yes | The occurrence the origin is on, by id (0 is the root). | minimum: ` 0 `; format: ` "uint64" ` |
| ` occurrence_name ` | ` string ` | Yes | That occurrence's name. |  |
| ` references ` | ` array ` of (` string `) | Yes | The faces and edges the origin is made on, by persistent name with the feature that made each: \`Feature (F3:top)\`. |  |
| ` side ` | ` string ` | Yes | The joint's side: \`a\` or \`b\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type JointProblem

` object `

A joint the solve reports: its id, name and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` joint ` | ` integer ` | Yes | The joint, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` name ` | ` string ` | Yes | The joint's name. |  |
| ` why ` | ` string ` | Yes | Why it conflicts or could not be applied. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` joints ` | ` array ` of ([` ConflictJoint `](#output-json-schema-type-conflictjoint)) | No | For a conflict: the joints of the loop it closes, around it, the conflicting joint last. |  |
| ` kind ` | [` ConflictKind `](#output-json-schema-type-conflictkind) \| ` null ` | No | For a conflict: what kind it is. Left out for an error, and in quiet replies. |  |
| ` message ` | ` string \| null ` | No | For a conflict: the joint's loop in words with the names of its joints and occurrences, and why it conflicts (\`why\` as before). Left out for an error, and in quiet replies. |  |
| ` occurrences ` | ` array ` of ([` ConflictOccurrence `](#output-json-schema-type-conflictoccurrence)) | No | For a conflict: the occurrences of that loop, around it. |  |
| ` origins ` | ` array ` of ([` ConflictOrigin `](#output-json-schema-type-conflictorigin)) | No | For a conflict: the origins of the loop's joints that hold persistent face or edge names, with the feature that made each. Left out when they hold none. |  |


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
    "ConflictJoint": {
      "description": "A joint of a conflicting loop.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name.",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "ConflictKind": {
      "description": "What a conflict is.",
      "oneOf": [
        {
          "const": "both_parts_held",
          "description": "The joint joins two held parts (grounded, or the root): nothing can move to close it.",
          "type": "string"
        },
        {
          "const": "over_constrained_loop",
          "description": "The joint closes a loop of joints that places its parts elsewhere: the loop is over-constrained.",
          "type": "string"
        },
        {
          "const": "loop_cannot_stay_closed",
          "description": "The loop meets at the values but would have to come apart on the way to them.",
          "type": "string"
        }
      ]
    },
    "ConflictOccurrence": {
      "description": "An occurrence of a conflicting loop.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "id": {
          "description": "The occurrence, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "name": {
          "description": "Its name (`root` for the root).",
          "type": "string"
        }
      },
      "required": [
        "id",
        "name"
      ],
      "type": "object"
    },
    "ConflictOrigin": {
      "description": "An origin of a conflicting loop's joint, with the persistent names it holds.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint the origin belongs to, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "occurrence": {
          "description": "The occurrence the origin is on, by id (0 is the root).",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "occurrence_name": {
          "description": "That occurrence's name.",
          "type": "string"
        },
        "references": {
          "description": "The faces and edges the origin is made on, by persistent name with the feature that made\neach: `Feature (F3:top)`.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "side": {
          "description": "The joint's side: `a` or `b`.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "side",
        "occurrence",
        "occurrence_name",
        "references"
      ],
      "type": "object"
    },
    "JointProblem": {
      "description": "A joint the solve reports: its id, name and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "joint": {
          "description": "The joint, by id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "joints": {
          "description": "For a conflict: the joints of the loop it closes, around it, the conflicting joint last.",
          "items": {
            "$ref": "#/$defs/ConflictJoint"
          },
          "type": "array"
        },
        "kind": {
          "anyOf": [
            {
              "$ref": "#/$defs/ConflictKind"
            },
            {
              "type": "null"
            }
          ],
          "description": "For a conflict: what kind it is. Left out for an error, and in quiet replies."
        },
        "message": {
          "description": "For a conflict: the joint's loop in words with the names of its joints and occurrences, and\nwhy it conflicts (`why` as before). Left out for an error, and in quiet replies.",
          "type": [
            "string",
            "null"
          ]
        },
        "name": {
          "description": "The joint's name.",
          "type": "string"
        },
        "occurrences": {
          "description": "For a conflict: the occurrences of that loop, around it.",
          "items": {
            "$ref": "#/$defs/ConflictOccurrence"
          },
          "type": "array"
        },
        "origins": {
          "description": "For a conflict: the origins of the loop's joints that hold persistent face or edge names,\nwith the feature that made each. Left out when they hold none.",
          "items": {
            "$ref": "#/$defs/ConflictOrigin"
          },
          "type": "array"
        },
        "why": {
          "description": "Why it conflicts or could not be applied.",
          "type": "string"
        }
      },
      "required": [
        "joint",
        "name",
        "why"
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
    "failing_joints": {
      "description": "Joints and mates that solved before and cannot now (the face, edge or origin they hold went),\nwith why, as `joint.solve` lists them in `errors`. They stay in the design. Absent when there\nare none.",
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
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
features?: [id|name], groups?: [folder ids], group?: folder id, position: insertion slot | after: id|name | before: id|name (exactly one; a feature that does not move, found in the timeline as it is when the command runs), active?: bool (true = the moved contents end up before the history marker, false = behind it; other features keep their state); atomically changes folder membership and moves all selected contents as one block; refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke → warnings?: [{feature, warning}] (the features whose warning the move gave, changed or ended: the warning now, null when it ended), failing_joints?: [{joint, name, why}] lists the joints and mates that solved before and cannot now, as joint.solve lists them in errors
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "reorder",
  "id": "timeline.move_many",
  "label": "Move Timeline Items",
  "panel": "",
  "params": "features?: [id|name], groups?: [folder ids], group?: folder id, position: insertion slot | after: id|name | before: id|name (exactly one; a feature that does not move, found in the timeline as it is when the command runs), active?: bool (true = the moved contents end up before the history marker, false = behind it; other features keep their state); atomically changes folder membership and moves all selected contents as one block; refused when a feature that worked would fail, unless allow_errors?: bool (default false): then made, and broken: [{feature, error}] lists the features it broke → warnings?: [{feature, warning}] (the features whose warning the move gave, changed or ended: the warning now, null when it ended), failing_joints?: [{joint, name, why}] lists the joints and mates that solved before and cannot now, as joint.solve lists them in errors",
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
| 0.79.0 (current) | metadata changed | output: modified |
| 0.77.0 | unchanged | unchanged |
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
