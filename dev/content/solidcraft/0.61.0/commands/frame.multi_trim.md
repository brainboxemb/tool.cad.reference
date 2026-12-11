{
  "referenceBackend": "solidcraft",
  "referenceCategory": "frame",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "frame.multi_trim",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/frame.multi_trim.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/frame.multi_trim.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/frame.multi_trim.json)

## Input JSON Schema

Set, change or remove one corner override of a Frame Member, as one undo step: the corner, crossing or overlap \`members\` meet at finished its own way. Replaces the override of the same members, or adds one. Returns the edited feature as \`frame.member\` does.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` FeatureRef `](#input-json-schema-type-featureref) | Yes | The Frame Member, by id or name. |  |
| ` members ` | [` TrimMembers `](#input-json-schema-type-trimmembers) | Yes | The members that meet there, in order. |  |
| ` flip ` | ` boolean \| null ` | No | The first two members as today's rules order them, swapped: the other one runs through. Without it the members are saved in the order given. | default: ` null ` |
| ` gap ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The corner's own weld gap (0 to 1000 mm, a length or an expression). Default: the frame's. An overlap takes none. |  |
| ` kind ` | [` TrimKind `](#input-json-schema-type-trimkind) \| ` null ` | No | The corner's type. Default: auto. |  |
| ` remove ` | ` boolean \| null ` | No | Take the override of these members away (the corner goes back to the frame's own rules); no \`kind\`, \`flip\` or \`gap\` with it. | default: ` null ` |


### Structure: ` gap `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` kind `

- ` anyOf 1 ` — [` TrimKind `](#input-json-schema-type-trimkind)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type FeatureRef

` integer \| string `

A feature by id (a whole number) or by name. minimum: ` 0 `


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type TrimKind

` string `

The corner's type: auto (the frame's own type, with this order), none, mitre or butt. enum: ` ["auto", "none", "mitre", "butt"] `


#### Input JSON Schema type TrimMembers

` array ` of (` string ` \| ` object `)

The members that meet at the corner, crossing or overlap, in order (the first runs through, or stays whole): line or pair ids, or \{feature?, line\} (\`feature\` only the frame's own name). minItems: ` 2 `; maxItems: ` 1000 `

- ` Array item ` — ` string ` \| ` object `
    - ` anyOf 1 ` — ` string `
    - ` anyOf 2 ` — ` object `
        - ` feature ` — ` string `
        - ` line ` — ` string ` (required in this object)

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
    "TrimKind": {
      "description": "The corner's type: auto (the frame's own type, with this order), none, mitre or butt.",
      "enum": [
        "auto",
        "none",
        "mitre",
        "butt"
      ],
      "type": "string"
    },
    "TrimMembers": {
      "description": "The members that meet at the corner, crossing or overlap, in order (the first runs through, or stays whole): line or pair ids, or {feature?, line} (`feature` only the frame's own name).",
      "items": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "properties": {
              "feature": {
                "type": "string"
              },
              "line": {
                "type": "string"
              }
            },
            "required": [
              "line"
            ],
            "type": "object"
          }
        ]
      },
      "maxItems": 1000,
      "minItems": 2,
      "type": "array"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Set, change or remove one corner override of a Frame Member, as one undo step: the corner, crossing or overlap\n`members` meet at finished its own way. Replaces the override of the same members, or adds one. Returns the\nedited feature as `frame.member` does.",
  "properties": {
    "feature": {
      "$ref": "#/$defs/FeatureRef",
      "description": "The Frame Member, by id or name."
    },
    "flip": {
      "default": null,
      "description": "The first two members as today's rules order them, swapped: the other one runs through. Without it the\nmembers are saved in the order given.",
      "type": [
        "boolean",
        "null"
      ]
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
      "description": "The corner's own weld gap (0 to 1000 mm, a length or an expression). Default: the frame's. An overlap takes\nnone."
    },
    "kind": {
      "anyOf": [
        {
          "$ref": "#/$defs/TrimKind"
        },
        {
          "type": "null"
        }
      ],
      "description": "The corner's type. Default: auto."
    },
    "members": {
      "$ref": "#/$defs/TrimMembers",
      "description": "The members that meet there, in order."
    },
    "remove": {
      "default": null,
      "description": "Take the override of these members away (the corner goes back to the frame's own rules); no `kind`, `flip`\nor `gap` with it.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "members"
  ],
  "title": "MultiTrimParams",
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
feature: the Frame Member (id or name); members: [2 to 1000 line or pair ids, or {feature?: the frame's own name, line}] (a corner, crossing or overlap of the frame, the members in order: the first runs through a butt, or stays whole at a crossing or overlap, and of three or more the first two make the corner); kind?: auto|none|mitre|butt (default auto: the frame's own type, with this order); flip?: bool (the first two in the order today's rules give them, swapped; without it the members are saved as given); gap?: length expr (this corner's weld gap, 0…1000 mm; default the frame's; an overlap takes none); remove?: bool (take the override of these members away, back to the frame's own rules; no kind, flip or gap with it). Replaces the override of the same members (any order) or adds one, as one undo step; the frame stays one timeline entry. Returns the edited feature as frame.member does
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "frame_member",
  "id": "frame.multi_trim",
  "label": "Multi-Trim Corner",
  "panel": "",
  "params": "feature: the Frame Member (id or name); members: [2 to 1000 line or pair ids, or {feature?: the frame's own name, line}] (a corner, crossing or overlap of the frame, the members in order: the first runs through a butt, or stays whole at a crossing or overlap, and of three or more the first two make the corner); kind?: auto|none|mitre|butt (default auto: the frame's own type, with this order); flip?: bool (the first two in the order today's rules give them, swapped; without it the members are saved as given); gap?: length expr (this corner's weld gap, 0…1000 mm; default the frame's; an overlap takes none); remove?: bool (take the override of these members away, back to the frame's own rules; no kind, flip or gap with it). Replaces the override of the same members (any order) or adds one, as one undo step; the frame stays one timeline entry. Returns the edited feature as frame.member does",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/frame.multi_trim.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/frame.multi_trim.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/frame.multi_trim.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/frame.multi_trim.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/frame.multi_trim.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/frame.multi_trim.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/frame.multi_trim.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/frame.multi_trim.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
