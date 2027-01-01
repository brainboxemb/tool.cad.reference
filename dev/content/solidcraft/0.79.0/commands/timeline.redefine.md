{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "timeline.redefine",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/timeline.redefine.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/timeline.redefine.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/timeline.redefine.json)

## Input JSON Schema

Rebuild a feature in place from its command and parameters, keeping its place in the timeline, its name and its folder. The feature's type can't change. Only the commands that make features are taken. When the edited feature fails to build, the call returns that error and the design is left as it was.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | [` CommandId `](#input-json-schema-type-commandid) | Yes | The command that makes the feature, as \`timeline.inspect\` and the timeline name it. |  |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | Yes | The feature, by id or name. |  |
| ` params ` | [` CommandParams `](#input-json-schema-type-commandparams) \| ` null ` | No | That command's parameters. Body and feature patterns also accept \`body\_name\_start\`, an integer \>= 0 (default 1), and \`body\_name\_template\`, a nonempty string. \`body\_name\_template\` cannot be used with \`body\_names\`. Default: none. |  |
| ` world ` | ` boolean \| null ` | No | Read every axis, direction, origin and translation in \`params\` in the world, also one with the same numbers as the saved one. Default: false, which keeps a value sent back as \`timeline.inspect\` prints it (in the component's coordinates) as saved. | default: ` null ` |


### Structure: ` params `

- ` anyOf 1 ` — [` CommandParams `](#input-json-schema-type-commandparams)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CommandId

` string `

The id of the command that makes the feature (\`solid.extrude\`, \`solid.fillet\`, …). Only the commands that make features are taken.


#### Input JSON Schema type CommandParams

` object `

The parameters of the feature's command, as \`describe\_command\` shows them for it: the feature is rebuilt from them. Keys it takes that this leaves out take their defaults, except that some are kept from the feature being edited: an extrude's or revolve's \`convention\` and an extrude's run-to body, a feature's \`participants\`, a frame member's \`names\` (when \`body\_name\` is unchanged) and \`next\_pair\`, a thread's old size, a perforation's outline and an emboss's face. Any value is read here and passed on, and the command refuses what is not its parameters. \`name\` is ignored: the feature keeps its name. Body and feature patterns accept \`body\_name\_start\` (integer \>= 0, default 1) and a \`body\_name\_template\` string or a \`body\_names\` list of pinned names; giving both is refused.


#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "CommandId": {
      "description": "The id of the command that makes the feature (`solid.extrude`, `solid.fillet`, …). Only the commands that make features are taken.",
      "type": "string"
    },
    "CommandParams": {
      "description": "The parameters of the feature's command, as `describe_command` shows them for it: the feature is rebuilt from them. Keys it takes that this leaves out take their defaults, except that some are kept from the feature being edited: an extrude's or revolve's `convention` and an extrude's run-to body, a feature's `participants`, a frame member's `names` (when `body_name` is unchanged) and `next_pair`, a thread's old size, a perforation's outline and an emboss's face. Any value is read here and passed on, and the command refuses what is not its parameters. `name` is ignored: the feature keeps its name. Body and feature patterns accept `body_name_start` (integer >= 0, default 1) and a `body_name_template` string or a `body_names` list of pinned names; giving both is refused.",
      "type": "object"
    },
    "FeatureRef": {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Rebuild a feature in place from its command and parameters, keeping its place in the\ntimeline, its name and its folder. The feature's type can't change. Only the commands that\nmake features are taken. When the edited feature fails to build, the call returns that error\nand the design is left as it was.",
  "properties": {
    "command": {
      "$ref": "#/$defs/CommandId",
      "description": "The command that makes the feature, as `timeline.inspect` and the timeline name it."
    },
    "feature": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The feature, by id or name."
    },
    "params": {
      "anyOf": [
        {
          "$ref": "#/$defs/CommandParams"
        },
        {
          "type": "null"
        }
      ],
      "description": "That command's parameters. Body and feature patterns also accept\n`body_name_start`, an integer >= 0 (default 1), and `body_name_template`,\na nonempty string. `body_name_template` cannot be used with `body_names`.\nDefault: none."
    },
    "world": {
      "default": null,
      "description": "Read every axis, direction, origin and translation in `params` in the world, also one\nwith the same numbers as the saved one. Default: false, which keeps a value sent back as\n`timeline.inspect` prints it (in the component's coordinates) as saved.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "command"
  ],
  "title": "TimelineRedefineParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.redefine\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes | The feature, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` recomputed ` | ` integer ` | Yes | How many features were rebuilt. | minimum: ` 0 `; format: ` "uint" ` |
| ` restored ` | ` integer ` | Yes | How many features took an earlier result for the same inputs instead of being rebuilt. | minimum: ` 0 `; format: ` "uint" ` |
| ` rolled_back ` | ` boolean ` | Yes | Whether the feature is after the history marker, so the edit is not built yet. |  |
| ` error ` | ` string \| null ` | No | Why the feature fails to build, when the edit was kept with the feature in its failed state (\`Session::set\_keep\_failed\_features\`, #34504). Left out otherwise. |  |
| ` failing ` | ` array ` of ([` FailingFeature `](#output-json-schema-type-failingfeature)) | No | Later features that worked before the edit and now fail. Absent when there are none. |  |
| ` failing_joints ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | No | Joints and mates that solved before and cannot now (the face, edge or origin they hold went), with why, as \`joint.solve\` lists them in \`errors\`. They stay in the design. Absent when there are none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` left_out ` | ` array ` of ([` LeftOut `](#output-json-schema-type-leftout)) | No | An Endplate Connector's picked ends that don't fit it (by their place in \`faces\`), and why. |  |
| ` note ` | ` string \| null ` | No | With \`rolled\_back\`: that the feature is not built, and what to do about it. Also that a loft saved leaning off its guide rails follows them after this edit, or a reduced fillet, kept at the radius an older version saved it with, gets the size this version builds, or which bodies an edit that names its bodies leaves the material and colour of behind. Also what went from the configuration table with an input the edit took away, and the cells that still read one. |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | That a join kept pieces that only touch as separate bodies, with the edit that makes them one body, as the reply of a new feature says it. Absent when it kept none. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` warning ` | ` string \| null ` | No | What the feature's command noticed building it. Also, where a value in \`params\` reads differently in the world and in the component's coordinates: that it was kept as saved, or that it was within 1e-9 of the saved one and read in the world. Absent when there is nothing. |  |


### Structure: ` failing `

- ` Array item ` — [` FailingFeature `](#output-json-schema-type-failingfeature)

### Structure: ` failing_joints `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

### Structure: ` left_out `

- ` Array item ` — [` LeftOut `](#output-json-schema-type-leftout)

### Structure: ` notice `

- ` anyOf 1 ` — [` FeatureNotice `](#output-json-schema-type-featurenotice)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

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


#### Output JSON Schema type FailingFeature

` object `

A feature that worked before a change and now fails to build.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` error ` | ` string ` | Yes | Why it fails. |  |
| ` feature ` | ` string ` | Yes | The feature's name. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`along\_line\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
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


#### Output JSON Schema type LeftOut

` object `

An end the command left out, by its place in \`faces\`, and why.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` index ` | ` integer ` | Yes |  | minimum: ` 0 `; format: ` "uint" ` |
| ` reason ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type NoticeAction

` object `

A command a notice offers to run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | The command's id. |  |
| ` label ` | ` string ` | Yes | The action's label. |  |
| ` params ` | ` not specified ` | Yes | Its parameters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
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
    "FailingFeature": {
      "description": "A feature that worked before a change and now fails to build.",
      "properties": {
        "error": {
          "description": "Why it fails.",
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
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold).",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "message": {
          "description": "The text to show.",
          "type": "string"
        }
      },
      "required": [
        "message",
        "contact",
        "action"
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
    "LeftOut": {
      "description": "An end the command left out, by its place in `faces`, and why.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "reason": {
          "type": "string"
        }
      },
      "required": [
        "index",
        "reason"
      ],
      "type": "object"
    },
    "NoticeAction": {
      "description": "A command a notice offers to run.",
      "properties": {
        "command": {
          "description": "The command's id.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "label": {
          "description": "The action's label.",
          "type": "string"
        },
        "params": {
          "description": "Its parameters."
        }
      },
      "required": [
        "label",
        "command",
        "params"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `timeline.redefine` returns.",
  "properties": {
    "error": {
      "description": "Why the feature fails to build, when the edit was kept with the feature in its failed\nstate (`Session::set_keep_failed_features`, #34504). Left out otherwise.",
      "type": [
        "string",
        "null"
      ]
    },
    "failing": {
      "description": "Later features that worked before the edit and now fail. Absent when there are none.",
      "items": {
        "$ref": "#/$defs/FailingFeature"
      },
      "type": "array"
    },
    "failing_joints": {
      "description": "Joints and mates that solved before and cannot now (the face, edge or origin they hold went),\nwith why, as `joint.solve` lists them in `errors`. They stay in the design. Absent when there\nare none.",
      "items": {
        "$ref": "#/$defs/JointProblem"
      },
      "type": "array"
    },
    "feature": {
      "description": "The feature, by id.",
      "format": "uint64",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "left_out": {
      "description": "An Endplate Connector's picked ends that don't fit it (by their place in `faces`), and why.",
      "items": {
        "$ref": "#/$defs/LeftOut"
      },
      "type": "array"
    },
    "note": {
      "description": "With `rolled_back`: that the feature is not built, and what to do about it. Also that a\nloft saved leaning off its guide rails follows them after this edit, or a reduced fillet,\nkept at the radius an older version saved it with, gets the size this version builds, or\nwhich bodies an edit that names its bodies leaves the material and colour of behind. Also\nwhat went from the configuration table with an input the edit took away, and the cells that\nstill read one.",
      "type": [
        "string",
        "null"
      ]
    },
    "notice": {
      "anyOf": [
        {
          "$ref": "#/$defs/FeatureNotice"
        },
        {
          "type": "null"
        }
      ],
      "description": "That a join kept pieces that only touch as separate bodies, with the edit that makes them\none body, as the reply of a new feature says it. Absent when it kept none."
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "recomputed": {
      "description": "How many features were rebuilt.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "restored": {
      "description": "How many features took an earlier result for the same inputs instead of being rebuilt.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "rolled_back": {
      "description": "Whether the feature is after the history marker, so the edit is not built yet.",
      "type": "boolean"
    },
    "warning": {
      "description": "What the feature's command noticed building it. Also, where a value in `params` reads\ndifferently in the world and in the component's coordinates: that it was kept as saved, or\nthat it was within 1e-9 of the saved one and read in the world. Absent when there is nothing.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "recomputed",
    "restored",
    "rolled_back"
  ],
  "title": "TimelineRedefined",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name, command: the feature's command id, params: its parameters (the feature is rebuilt in place; an axis, direction, origin or translation equal to the saved one, in the component's coordinates as timeline.inspect prints it, is kept as saved, any other is read as the command reads it), world?: bool (default false: true reads every one in the world, also where it matches the saved numbers) → feature, recomputed, restored, rolled_back: bool (the feature is after the history marker, so the edit is not built yet; `note` then says so), failing?: [{feature, error}] lists later features that worked before the edit and now fail, failing_joints?: [{joint, name, why}] lists the joints and mates that solved before and cannot now, as joint.solve lists them in errors, warning? (also says which values were kept as saved, or read in the world within 1e-9 of the saved ones, where the two readings differ), notice?: {message, contact, action} (a join kept pieces that only touch as separate bodies: why, and the command that makes them one body)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "timeline.redefine",
  "label": "Edit Feature",
  "panel": "",
  "params": "feature: id|name, command: the feature's command id, params: its parameters (the feature is rebuilt in place; an axis, direction, origin or translation equal to the saved one, in the component's coordinates as timeline.inspect prints it, is kept as saved, any other is read as the command reads it), world?: bool (default false: true reads every one in the world, also where it matches the saved numbers) → feature, recomputed, restored, rolled_back: bool (the feature is after the history marker, so the edit is not built yet; `note` then says so), failing?: [{feature, error}] lists later features that worked before the edit and now fail, failing_joints?: [{joint, name, why}] lists the joints and mates that solved before and cannot now, as joint.solve lists them in errors, warning? (also says which values were kept as saved, or read in the world within 1e-9 of the saved ones, where the two readings differ), notice?: {message, contact, action} (a join kept pieces that only touch as separate bodies: why, and the command that makes them one body)",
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
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | input: modified |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | input: modified, output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
