{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "frame.remove_member",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/frame.remove_member.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/frame.remove_member.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/frame.remove_member.json)

## Input JSON Schema

Take tubes out of a Frame Member, as one undo step: a pair goes from its \`pairs\`, a sketch line from its \`lines\` (the line stays in its sketch). Taking out its last tube deletes the Frame Member. Returns the edited feature, or \`\{deleted\}\` with the deleted feature's name.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` members ` | [` RemovedMembers `](#input-json-schema-type-removedmembers) | Yes | The tubes to take out. |  |


### Referenced types

#### Input JSON Schema type RemovedMembers

` array ` of (` object `)

The tubes to take out, all of one Frame Member: the feature by id or name, and the tube's line or pair id. minItems: ` 1 `; maxItems: ` 1000 `

- ` Array item ` — ` object `
    - ` feature ` — ` integer \| string ` (required in this object): minimum: ` 0 `
    - ` line ` — ` string ` (required in this object)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "RemovedMembers": {
      "description": "The tubes to take out, all of one Frame Member: the feature by id or name, and the tube's line or pair id.",
      "items": {
        "additionalProperties": false,
        "properties": {
          "feature": {
            "minimum": 0,
            "type": [
              "integer",
              "string"
            ]
          },
          "line": {
            "type": "string"
          }
        },
        "required": [
          "feature",
          "line"
        ],
        "type": "object"
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Take tubes out of a Frame Member, as one undo step: a pair goes from its `pairs`, a sketch\nline from its `lines` (the line stays in its sketch). Taking out its last tube deletes the\nFrame Member. Returns the edited feature, or `{deleted}` with the deleted feature's name.",
  "properties": {
    "members": {
      "$ref": "#/$defs/RemovedMembers",
      "description": "The tubes to take out."
    }
  },
  "required": [
    "members"
  ],
  "title": "RemoveMemberParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`frame.remove\_member\` returns: the edited feature, or the deleted one's name.

- ` anyOf 1 ` — [` FeatureResult `](#output-json-schema-type-featureresult)
- ` anyOf 2 ` — [` MemberFeatureDeleted `](#output-json-schema-type-memberfeaturedeleted)

### Referenced types

#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`along\_line\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type FeatureResult

` object `

What a feature command returns.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds; \`null\` when that is not known (its result was taken from a design file that keeps no times, and not evaluated since). | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` error ` | ` string \| null ` | No | Why the feature fails to build, when it was kept in its failed state (\`Session::set\_keep\_failed\_features\`, #34504). Left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` picks ` | ` array ` of ([` PickedEdge `](#output-json-schema-type-pickededge)) | No | A new fillet's or chamfer's edge picks, in the order given: the edge each one took and how far the pick was from it. A pick farther off than a five-hundredth of its body's size (at least 0.001 mm) is also named in \`warning\`. Left out by every other feature. |  |


#### Output JSON Schema type MemberFeatureDeleted

` object `

What \`frame.remove\_member\` returns when its last tube went with the feature.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` deleted ` | ` string ` | Yes | The name of the Frame Member deleted with its last tube. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


#### Output JSON Schema type NoticeAction

` object `

A command a notice offers to run.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` command ` | ` string ` | Yes | The command's id. |  |
| ` label ` | ` string ` | Yes | The action's label. |  |
| ` params ` | ` not specified ` | Yes | Its parameters. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type PickedEdge

` object `

Where one edge pick of a fillet or chamfer landed.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body the edge is on. |  |
| ` distance ` | ` number \| null ` | Yes | The distance from the pick to the edge, in mm; \`null\` where none is measured (a seam). | format: ` "double" ` |
| ` edge ` | ` string ` | Yes | The edge's name (as \`model.faces\` names its faces); empty when it has none. |  |
| ` index ` | ` integer ` | Yes | The edge's index in its body's edge order (as \`body\_topology\` lists them). | minimum: ` 0 `; format: ` "uint" ` |
| ` pick ` | ` array ` of (` number `) | Yes | The point picked. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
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
    "FeatureResult": {
      "description": "What a feature command returns.",
      "properties": {
        "bodies": {
          "description": "Every body after the feature.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "changed_bodies": {
          "description": "Bodies that were there before and now have other geometry.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "component": {
          "description": "The component a feature made with `operation: new_component`. Left out otherwise.",
          "format": "uint64",
          "minimum": 0,
          "type": [
            "integer",
            "null"
          ]
        },
        "created_bodies": {
          "description": "The bodies the feature made.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "error": {
          "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
          "type": [
            "string",
            "null"
          ]
        },
        "feature": {
          "description": "The new feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "ms": {
          "description": "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "name": {
          "description": "The new feature's name.",
          "type": "string"
        },
        "note": {
          "description": "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302).",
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
          "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
        },
        "param_warnings": {
          "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "picks": {
          "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
          "items": {
            "$ref": "#/$defs/PickedEdge"
          },
          "type": "array"
        },
        "removed_bodies": {
          "description": "Bodies that are gone.",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "warning": {
          "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "feature",
        "name",
        "bodies",
        "created_bodies",
        "changed_bodies",
        "removed_bodies",
        "warning",
        "ms"
      ],
      "type": "object"
    },
    "MemberFeatureDeleted": {
      "description": "What `frame.remove_member` returns when its last tube went with the feature.",
      "properties": {
        "deleted": {
          "description": "The name of the Frame Member deleted with its last tube.",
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
    },
    "PickedEdge": {
      "description": "Where one edge pick of a fillet or chamfer landed.",
      "properties": {
        "body": {
          "description": "The body the edge is on.",
          "type": "string"
        },
        "distance": {
          "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "edge": {
          "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
          "type": "string"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "index": {
          "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "pick": {
          "description": "The point picked.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "pick",
        "body",
        "edge",
        "index",
        "distance"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "anyOf": [
    {
      "$ref": "#/$defs/FeatureResult"
    },
    {
      "$ref": "#/$defs/MemberFeatureDeleted"
    }
  ],
  "description": "What `frame.remove_member` returns: the edited feature, or the deleted one's name.",
  "title": "RemoveMemberResult"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
members: [{feature: id|name, line: the tube's line or pair id}] (1…1000, all of one Frame Member). Takes those tubes out as one undo step: a pair goes from the feature's pairs, a sketch line from its lines (the line stays in its sketch; a feature on every line of its sketch lists the others from then on), and the corner overrides that name a tube taken out go too. Taking out the last tube deletes the Frame Member. Returns the edited feature as frame.member does, or {deleted: the feature's name}
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "frame.remove_member",
  "label": "Remove Tube",
  "panel": "",
  "params": "members: [{feature: id|name, line: the tube's line or pair id}] (1…1000, all of one Frame Member). Takes those tubes out as one undo step: a pair goes from the feature's pairs, a sketch line from its lines (the line stays in its sketch; a feature on every line of its sketch lists the others from then on), and the corner overrides that name a tube taken out go too. Taking out the last tube deletes the Frame Member. Returns the edited feature as frame.member does, or {deleted: the feature's name}",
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
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | added | not compared |

Metadata changes are not a compatibility guarantee.
