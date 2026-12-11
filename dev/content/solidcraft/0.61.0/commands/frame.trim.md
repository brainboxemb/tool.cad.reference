{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "frame.trim",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/frame.trim.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/frame.trim.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/frame.trim.json)

## Input JSON Schema

Trim or extend frame members to member sides, planes, planar faces, points, straight lines, faces or bodies.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` members ` | [` Members `](#input-json-schema-type-members) | Yes | Members to rebuild, by body name or \{feature, line\}. Between 1 and 1000 members. |  |
| ` to ` | [` Targets `](#input-json-schema-type-targets) | Yes | One or more member sides, \{plane\} picks, persisted \{plane\_ref\} attachments, \{point\}, \{line\} or \{surface\} references, or \{body\} names. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` end ` | [` End `](#input-json-schema-type-end) \| ` null ` | No | Which end moves. Default: auto, the end nearer each target. |  |
| ` gap ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | Weld gap in design length units or a length expression. Default: 0; at most 1 m. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` end `

- ` anyOf 1 ` — [` End `](#input-json-schema-type-end)
- ` anyOf 2 ` — ` null `

### Structure: ` gap `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type End

` string `

The end to move. enum: ` ["auto", "start", "end"] `


#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Member

` string ` \| ` object `

A frame member body name, or its creating feature and sketch line.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` object `
    - ` feature ` — [` IdOrName `](#input-json-schema-type-idorname) (required in this object)
    - ` line ` — ` string ` (required in this object)

#### Input JSON Schema type Members

` string ` \| ` array ` of ([` Member `](#input-json-schema-type-member))

One member or a list of members.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of ([` Member `](#input-json-schema-type-member))
    - ` Array item ` — [` Member `](#input-json-schema-type-member)

#### Input JSON Schema type Side

` string `

A profile side of a target member. enum: ` ["right", "left", "top", "bottom"] `


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type Target

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object ` \| [` Member `](#input-json-schema-type-member)

A member, its profile side, a plane/planar face, a point, a straight line, a face or a body.

- ` anyOf 1 ` — ` object `
    - ` member ` — [` Member `](#input-json-schema-type-member) (required in this object)
    - ` side ` — [` Side `](#input-json-schema-type-side) \| ` null `
        - ` anyOf 1 ` — [` Side `](#input-json-schema-type-side)
        - ` anyOf 2 ` — ` null `
- ` anyOf 2 ` — ` object `
    - ` plane ` — ` any ` (required in this object)
- ` anyOf 3 ` — ` object `
    - ` plane_ref ` — ` any ` (required in this object)
- ` anyOf 4 ` — ` object `: A point reference: the end is cut square to the member through it.
    - ` point ` — ` any ` (required in this object)
- ` anyOf 5 ` — ` object `: A straight line reference: the end is cut in the plane through it nearest square to the member.
    - ` line ` — ` any ` (required in this object)
- ` anyOf 6 ` — ` object `: A face reference: the end is run on past it and cut by its surface, extended.
    - ` surface ` — ` any ` (required in this object)
- ` anyOf 7 ` — ` object `: A body's name (a member's too): the end is run on past it and coped to its real shape.
    - ` body ` — ` string ` (required in this object)
- ` anyOf 8 ` — [` Member `](#input-json-schema-type-member)

#### Input JSON Schema type Targets

` array ` of ([` Target `](#input-json-schema-type-target)) \| [` Target `](#input-json-schema-type-target)

One target or a list of targets.

- ` anyOf 1 ` — ` array ` of ([` Target `](#input-json-schema-type-target))
    - ` Array item ` — [` Target `](#input-json-schema-type-target)
- ` anyOf 2 ` — [` Target `](#input-json-schema-type-target)

### Exact Input JSON Schema

```json
{
  "$defs": {
    "End": {
      "description": "The end to move.",
      "enum": [
        "auto",
        "start",
        "end"
      ],
      "type": "string"
    },
    "IdOrName": {
      "description": "A feature's id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
    },
    "LengthExpr": {
      "anyOf": [
        {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        {
          "maxLength": 4096,
          "minLength": 1,
          "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
          "type": "string"
        }
      ],
      "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
    },
    "Member": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "properties": {
            "feature": {
              "$ref": "#/$defs/IdOrName"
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
        }
      ],
      "description": "A frame member body name, or its creating feature and sketch line."
    },
    "Members": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "$ref": "#/$defs/Member"
          },
          "type": "array"
        }
      ],
      "description": "One member or a list of members."
    },
    "Side": {
      "description": "A profile side of a target member.",
      "enum": [
        "right",
        "left",
        "top",
        "bottom"
      ],
      "type": "string"
    },
    "StringList": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "type": "array"
        }
      ],
      "description": "A name, or a list of names."
    },
    "Target": {
      "anyOf": [
        {
          "properties": {
            "member": {
              "$ref": "#/$defs/Member"
            },
            "side": {
              "anyOf": [
                {
                  "$ref": "#/$defs/Side"
                },
                {
                  "type": "null"
                }
              ]
            }
          },
          "required": [
            "member"
          ],
          "type": "object"
        },
        {
          "properties": {
            "plane": true
          },
          "required": [
            "plane"
          ],
          "type": "object"
        },
        {
          "properties": {
            "plane_ref": true
          },
          "required": [
            "plane_ref"
          ],
          "type": "object"
        },
        {
          "description": "A point reference: the end is cut square to the member through it.",
          "properties": {
            "point": true
          },
          "required": [
            "point"
          ],
          "type": "object"
        },
        {
          "description": "A straight line reference: the end is cut in the plane through it nearest square to the member.",
          "properties": {
            "line": true
          },
          "required": [
            "line"
          ],
          "type": "object"
        },
        {
          "description": "A face reference: the end is run on past it and cut by its surface, extended.",
          "properties": {
            "surface": true
          },
          "required": [
            "surface"
          ],
          "type": "object"
        },
        {
          "description": "A body's name (a member's too): the end is run on past it and coped to its real shape.",
          "properties": {
            "body": {
              "type": "string"
            }
          },
          "required": [
            "body"
          ],
          "type": "object"
        },
        {
          "$ref": "#/$defs/Member"
        }
      ],
      "description": "A member, its profile side, a plane/planar face, a point, a straight line, a face or a body."
    },
    "Targets": {
      "anyOf": [
        {
          "items": {
            "$ref": "#/$defs/Target"
          },
          "type": "array"
        },
        {
          "$ref": "#/$defs/Target"
        }
      ],
      "description": "One target or a list of targets."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Trim or extend frame members to member sides, planes, planar faces, points, straight lines, faces or bodies.",
  "properties": {
    "body_name": {
      "default": null,
      "description": "The new body's name.",
      "type": [
        "string",
        "null"
      ]
    },
    "body_names": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Names for the new bodies, in order."
    },
    "end": {
      "anyOf": [
        {
          "$ref": "#/$defs/End"
        },
        {
          "type": "null"
        }
      ],
      "description": "Which end moves. Default: auto, the end nearer each target."
    },
    "gap": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Weld gap in design length units or a length expression. Default: 0; at most 1 m."
    },
    "members": {
      "$ref": "#/$defs/Members",
      "description": "Members to rebuild, by body name or {feature, line}. Between 1 and 1000 members."
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "participants": {
      "anyOf": [
        {
          "$ref": "#/$defs/StringList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies taking part, each an existing body or `*`; what that changes depends on the\nfeature."
    },
    "to": {
      "$ref": "#/$defs/Targets",
      "description": "One or more member sides, {plane} picks, persisted {plane_ref} attachments, {point}, {line} or {surface} references, or {body} names."
    }
  },
  "required": [
    "members",
    "to"
  ],
  "title": "TrimParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What a feature command returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` array ` of (` string `) | Yes | Every body after the feature. |  |
| ` changed_bodies ` | ` array ` of (` string `) | Yes | Bodies that were there before and now have other geometry. |  |
| ` created_bodies ` | ` array ` of (` string `) | Yes | The bodies the feature made. |  |
| ` feature ` | ` integer ` | Yes | The new feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` ms ` | ` number \| null ` | Yes | How long the feature took to evaluate, in milliseconds. | format: ` "double" ` |
| ` name ` | ` string ` | Yes | The new feature's name. |  |
| ` removed_bodies ` | ` array ` of (` string `) | Yes | Bodies that are gone. |  |
| ` warning ` | ` string \| null ` | Yes | A warning from the evaluation (a Boolean that needed a retry, a reference found again elsewhere), or \`null\`. |  |
| ` component ` | ` integer \| null ` | No | The component a feature made with \`operation: new\_component\`. Left out otherwise. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` note ` | ` string \| null ` | No | An informational message: a hole's start moved to the first face, or a cut or intersect split a body into pieces (each with its volume; the first keeps the body's name, #29302). |  |
| ` notice ` | [` FeatureNotice `](#output-json-schema-type-featurenotice) \| ` null ` | No | A join that split pieces into bodies of their own because they touch the others only along an edge or at a point (its \`touching: separate\`): what to tell the user, and the edit that makes them one body instead. Left out otherwise, also when the join kept pieces that touch nothing in one body. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Structure: ` changed_bodies `

- ` Array item ` — ` string `

### Structure: ` created_bodies `

- ` Array item ` — ` string `

### Structure: ` notice `

- ` anyOf 1 ` — [` FeatureNotice `](#output-json-schema-type-featurenotice)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type FeatureNotice

` object `

Something a feature's result tells the user without stopping them, with an action to take.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` action ` | [` NoticeAction `](#output-json-schema-type-noticeaction) | Yes | The command that changes the feature as the notice offers. |  |
| ` contact ` | ` string ` | Yes | How the bodies split off touched the others: \`along\_edge\`, \`at\_point\` or \`touching\` (along a line or at a point their boundaries don't hold). |  |
| ` message ` | ` string ` | Yes | The text to show. |  |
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
    "FeatureNotice": {
      "description": "Something a feature's result tells the user without stopping them, with an action to take.",
      "properties": {
        "action": {
          "$ref": "#/$defs/NoticeAction",
          "description": "The command that changes the feature as the notice offers."
        },
        "contact": {
          "description": "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold).",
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
      "description": "How long the feature took to evaluate, in milliseconds.",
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
  "title": "FeatureResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
members: [member…] (the members to trim or extend: each a member's body name, or {feature: the frame member feature (name or id), line: its line's id}); to: [target…] (or one target: what each member's end is trimmed or extended to: a member (its body name, or {member, side?: right|left|top|bottom of its profile; default the side the trimmed member meets}): a butt joint against that side, worked out from its line and profile so it follows edits; or {plane: XY|XZ|YZ|a construction plane|{origin, normal}|{face: [x,y,z]} a planar face}, or {plane_ref} a plane as the design saves it, as Edit Feature keeps it; or {point: a point reference as `construct` reads it: {vertex: [x,y,z]}, {sketch, point}, {construct_point: name}, the origin…}: the end cut square to the member through the point; or {line: a line reference: {edge: [x,y,z]}, {sketch, curve} a sketch line, {axis: name}…}: the end cut in the plane through the line nearest square to the member, a line along the member refused; or {surface: a face reference, {face: [x,y,z]}}: the end run on past the face and cut by its surface (extended), flat or curved; or {body: a body's name, a member's too}: the end run on past the body and coped to its real shape (a solid cut out of the member, a surface body cutting it); a surface or body must cut across the member's whole section, the piece holding the member's middle is kept, takes no gap, and a member coped so reads as changed after; points and lines as saved ({type, …}) too, as Edit Feature keeps them); end?: auto|start|end (which end of each member moves; default auto: for each target the end nearer it); gap?: length expr (the weld gap between each end and its target, default 0, at most 1 m). Each member's end that meets a target is rebuilt flat against it (a slanted face cuts it at a slant); a member keeps its body and name. Members changed by later features are refused as members or member targets; use a planar face target for a modified body. Every member must meet a target, and two targets may not move the same end. Returns the feature and the bodies it changed
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "frame_trim",
  "id": "frame.trim",
  "label": "Trim/Extend",
  "panel": "MODIFY",
  "params": "members: [member…] (the members to trim or extend: each a member's body name, or {feature: the frame member feature (name or id), line: its line's id}); to: [target…] (or one target: what each member's end is trimmed or extended to: a member (its body name, or {member, side?: right|left|top|bottom of its profile; default the side the trimmed member meets}): a butt joint against that side, worked out from its line and profile so it follows edits; or {plane: XY|XZ|YZ|a construction plane|{origin, normal}|{face: [x,y,z]} a planar face}, or {plane_ref} a plane as the design saves it, as Edit Feature keeps it; or {point: a point reference as `construct` reads it: {vertex: [x,y,z]}, {sketch, point}, {construct_point: name}, the origin…}: the end cut square to the member through the point; or {line: a line reference: {edge: [x,y,z]}, {sketch, curve} a sketch line, {axis: name}…}: the end cut in the plane through the line nearest square to the member, a line along the member refused; or {surface: a face reference, {face: [x,y,z]}}: the end run on past the face and cut by its surface (extended), flat or curved; or {body: a body's name, a member's too}: the end run on past the body and coped to its real shape (a solid cut out of the member, a surface body cutting it); a surface or body must cut across the member's whole section, the piece holding the member's middle is kept, takes no gap, and a member coped so reads as changed after; points and lines as saved ({type, …}) too, as Edit Feature keeps them); end?: auto|start|end (which end of each member moves; default auto: for each target the end nearer it); gap?: length expr (the weld gap between each end and its target, default 0, at most 1 m). Each member's end that meets a target is rebuilt flat against it (a slanted face cuts it at a slant); a member keeps its body and name. Members changed by later features are refused as members or member targets; use a planar face target for a modified body. Every member must meet a target, and two targets may not move the same end. Returns the feature and the bodies it changed",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "WELDMENTS"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/frame.trim.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/frame.trim.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/frame.trim.md) | metadata changed | input: modified |
| [0.53.0](../../0.53.0/commands/frame.trim.md) | metadata changed | input: modified |
| [0.52.0](../../0.52.0/commands/frame.trim.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/frame.trim.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/frame.trim.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
