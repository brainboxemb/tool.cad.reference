{
  "referenceBackend": "solidcraft",
  "referenceCategory": "timeline",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "timeline.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/timeline.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/timeline.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/timeline.edit.json)

## Input JSON Schema

Change a feature's fields: \`set\` is merged into the feature's definition as \`timeline.inspect\` returns it, and the design is rebuilt. The feature's type can't change. When the edited feature fails to build, the call returns that build error.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | Yes | The feature, by id or name. |  |
| ` set ` | [` SetFields `](#input-json-schema-type-setfields) | Yes | The fields to change. |  |


### Referenced types

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


#### Input JSON Schema type SetFields

` object `

The fields to change, merged into the feature's definition as \`timeline.inspect\` returns it, e.g. \{"extent": \{"distance": "30"\}\} for an extrude or \{"angle": "90 deg"\} for a revolve. A dotted key names a nested field (\{"plane.distance": "8 mm"\} is \{"plane": \{"distance": "8 mm"\}\}). Expressions are text, or a number in mm or degrees. A hole's \`direction\` may be \`null\`: it clears the direction, and the hole drills along the normal of the face its position lies on again. A field the definition doesn't have is refused.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "FeatureRef": {
      "description": "A feature by id (a whole number) or by name.",
      "minimum": 0,
      "type": [
        "integer",
        "string"
      ]
    },
    "SetFields": {
      "description": "The fields to change, merged into the feature's definition as `timeline.inspect` returns it, e.g. {\"extent\": {\"distance\": \"30\"}} for an extrude or {\"angle\": \"90 deg\"} for a revolve. A dotted key names a nested field ({\"plane.distance\": \"8 mm\"} is {\"plane\": {\"distance\": \"8 mm\"}}). Expressions are text, or a number in mm or degrees. A hole's `direction` may be `null`: it clears the direction, and the hole drills along the normal of the face its position lies on again. A field the definition doesn't have is refused.",
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Change a feature's fields: `set` is merged into the feature's definition as\n`timeline.inspect` returns it, and the design is rebuilt. The feature's type can't change. When the edited feature fails to build, the call returns\nthat build error.",
  "properties": {
    "feature": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The feature, by id or name."
    },
    "set": {
      "$ref": "#/$defs/SetFields",
      "description": "The fields to change."
    }
  },
  "required": [
    "feature",
    "set"
  ],
  "title": "TimelineEditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`timeline.edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes | The feature, by id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` recomputed ` | ` integer ` | Yes | How many features were rebuilt. | minimum: ` 0 `; format: ` "uint" ` |
| ` restored ` | ` integer ` | Yes | How many features took an earlier result for the same inputs instead of being rebuilt. | minimum: ` 0 `; format: ` "uint" ` |
| ` failing ` | ` array ` of ([` FailingFeature `](#output-json-schema-type-failingfeature)) | No | Features that worked before the edit and now fail. Absent when there are none. |  |
| ` failing_joints ` | ` array ` of ([` JointProblem `](#output-json-schema-type-jointproblem)) | No | Joints and mates that solved before and cannot now (the face, edge or origin they hold went), with why, as \`joint.solve\` lists them in \`errors\`. They stay in the design. Absent when there are none. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | That a loft saved leaning off its guide rails follows them after this edit, or that a reduced fillet, kept at the radius an older version saved it with, gets the size this version builds. Also what went from the configuration table with an input the edit took away, and the cells that still read one. Absent otherwise. |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | That a join kept pieces that only touch as separate bodies, with the edit that makes them one body, as the reply of a new feature says it. Absent when it kept none. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` failing `

- ` Array item ` — [` FailingFeature `](#output-json-schema-type-failingfeature)

### Structure: ` failing_joints `

- ` Array item ` — [` JointProblem `](#output-json-schema-type-jointproblem)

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
  "description": "What `timeline.edit` returns.",
  "properties": {
    "failing": {
      "description": "Features that worked before the edit and now fail. Absent when there are none.",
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
    "note": {
      "description": "That a loft saved leaning off its guide rails follows them after this edit, or that a\nreduced fillet, kept at the radius an older version saved it with, gets the size this\nversion builds. Also what went from the configuration table with an input the edit took\naway, and the cells that still read one. Absent otherwise.",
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
    }
  },
  "required": [
    "feature",
    "recomputed",
    "restored"
  ],
  "title": "TimelineEditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: id|name, set: {fields to change, merged into the feature's definition as timeline.inspect returns it, e.g. {"extent": {"distance": "30"}} (extrude), {"angle": "90 deg"} (revolve); a dotted key names a nested field ({"plane.distance": "8 mm"} = {"plane": {"distance": "8 mm"}}); expressions are text, or a number in mm or degrees; a hole's `direction: null` clears its direction: it drills along the normal of the face its position lies on again, as a hole made without `direction`; a hole's `clearance: null` (or a `thread` given) drops its bolt record: a hole that followed a bolt parameter keeps the size it has now, and a recess its screw head sized is cut at its field's size, without the allowance, as taking the head off in Edit Hole does; a size given (`diameter`, `hole.cb_diameter`, `far.cb_diameter`) is the hole's own, even at the text it had; a change to `name`, `suppressed` or `component` is refused: timeline.rename, timeline.suppress and component.move_features make it} → recomputed: features rebuilt, restored: features whose earlier result for the same inputs was reused, failing?: [{feature, error}] lists features that worked before the change and now fail, failing_joints?: [{joint, name, why}] lists the joints and mates that solved before and cannot now, as joint.solve lists them in errors, notice?: {message, contact, action} (a join kept pieces that only touch as separate bodies: why, and the command that makes them one body)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "edit",
  "id": "timeline.edit",
  "label": "Edit Feature",
  "panel": "",
  "params": "feature: id|name, set: {fields to change, merged into the feature's definition as timeline.inspect returns it, e.g. {\"extent\": {\"distance\": \"30\"}} (extrude), {\"angle\": \"90 deg\"} (revolve); a dotted key names a nested field ({\"plane.distance\": \"8 mm\"} = {\"plane\": {\"distance\": \"8 mm\"}}); expressions are text, or a number in mm or degrees; a hole's `direction: null` clears its direction: it drills along the normal of the face its position lies on again, as a hole made without `direction`; a hole's `clearance: null` (or a `thread` given) drops its bolt record: a hole that followed a bolt parameter keeps the size it has now, and a recess its screw head sized is cut at its field's size, without the allowance, as taking the head off in Edit Hole does; a size given (`diameter`, `hole.cb_diameter`, `far.cb_diameter`) is the hole's own, even at the text it had; a change to `name`, `suppressed` or `component` is refused: timeline.rename, timeline.suppress and component.move_features make it} → recomputed: features rebuilt, restored: features whose earlier result for the same inputs was reused, failing?: [{feature, error}] lists features that worked before the change and now fail, failing_joints?: [{joint, name, why}] lists the joints and mates that solved before and cannot now, as joint.solve lists them in errors, notice?: {message, contact, action} (a join kept pieces that only touch as separate bodies: why, and the command that makes them one body)",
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
| 0.76.0 | metadata changed | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | input: modified |
| 0.53.0 | metadata changed | output: modified |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
