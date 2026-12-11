{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "surface.thicken",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/surface.thicken.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/surface.thicken.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/surface.thicken.json)

## Input JSON Schema

Give surface bodies a thickness, making solids, and combine them with other bodies. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` bodies ` | ` string ` \| ` array ` of (` string `) | Yes | The surface bodies, by name: one, or a list of 1 to 10 000. |  |
| ` thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | How thick, along each surface's normal; negative: against it. |  |
| ` all_bodies_touched ` | ` boolean ` | No | True with no \`targets\`: a Join, Cut or Intersect takes every body it touches each time the model rebuilds, hidden or not, without a default of its own: the window's All. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` component_name ` | ` string \| null ` | No | With \`new\_component\`: the component's name. Default: \`Component1\`, \`Component2\`… | default: ` null ` |
| ` keep_removed ` | ` boolean \| null ` | No | A cut only: each body the cut takes material from also gives a new body of that material, the first named \`body\_name\` where the command takes one. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` new_component ` | ` boolean \| null ` | No | True: as \`operation: new\_component\`. False, in \`timeline.redefine\`: take the feature out of the component it started. | default: ` null ` |
| ` operation ` | [` Operation `](#input-json-schema-type-operation) \| ` null ` | No | How the thickened bodies combine with existing ones. Default: new. |  |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` symmetric ` | ` boolean \| null ` | No | True: half the thickness each side of the surface. Default: false. | default: ` null ` |
| ` targets ` | [` NameList `](#input-json-schema-type-namelist) \| ` null ` | No | The bodies a join, cut or intersect works on, by name. Default: every body in the active component. |  |
| ` touching ` | [` Touching `](#input-json-schema-type-touching) \| ` null ` | No | What a join makes of pieces that share no face. Default: separate. |  |


### Structure: ` bodies `

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): minItems: ` 1 `; maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` operation `

- ` anyOf 1 ` — [` Operation `](#input-json-schema-type-operation)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` targets `

- ` anyOf 1 ` — [` NameList `](#input-json-schema-type-namelist)
- ` anyOf 2 ` — ` null `

### Structure: ` touching `

- ` anyOf 1 ` — [` Touching `](#input-json-schema-type-touching)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type NameList

` string ` \| ` array ` of (` string `)

A name, or a list of names (at most 10000).

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type Operation

` string `

How the feature combines with existing bodies: new, join, cut or intersect. The others are aliases. Matching ignores case, spaces, '\_' and '-'. enum: ` ["new", "join", "cut", "intersect", "new_body", "newbody", "new_component", "newcomponent", "union", "add", "subtract", "difference", "intersection"] `


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

#### Input JSON Schema type Touching

` string `

What a join makes of pieces that share no face: separate (the default) makes each piece that touches another only along an edge or at a point a body of its own and keeps pieces that touch nothing in one body; one\_body keeps every piece in one body. enum: ` ["separate", "one_body"] `


### Exact Input JSON Schema

```json
{
  "$defs": {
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
    "NameList": {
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
      "description": "A name, or a list of names (at most 10000)."
    },
    "Operation": {
      "description": "How the feature combines with existing bodies: new, join, cut or intersect. The others are aliases. Matching ignores case, spaces, '_' and '-'.",
      "enum": [
        "new",
        "join",
        "cut",
        "intersect",
        "new_body",
        "newbody",
        "new_component",
        "newcomponent",
        "union",
        "add",
        "subtract",
        "difference",
        "intersection"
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
    "Touching": {
      "description": "What a join makes of pieces that share no face: separate (the default) makes each piece that touches another only along an edge or at a point a body of its own and keeps pieces that touch nothing in one body; one_body keeps every piece in one body.",
      "enum": [
        "separate",
        "one_body"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Give surface bodies a thickness, making solids, and combine them with other bodies. One undo\nstep.",
  "properties": {
    "all_bodies_touched": {
      "description": "True with no `targets`: a Join, Cut or Intersect takes every body it touches each time\nthe model rebuilds, hidden or not, without a default of its own: the window's All.",
      "type": "boolean"
    },
    "bodies": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 10000,
          "minItems": 1,
          "type": "array"
        }
      ],
      "description": "The surface bodies, by name: one, or a list of 1 to 10 000."
    },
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
    "component_name": {
      "default": null,
      "description": "With `new_component`: the component's name. Default: `Component1`, `Component2`…",
      "type": [
        "string",
        "null"
      ]
    },
    "keep_removed": {
      "default": null,
      "description": "A cut only: each body the cut takes material from also gives a new body of that\nmaterial, the first named `body_name` where the command takes one. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "new_component": {
      "default": null,
      "description": "True: as `operation: new_component`. False, in `timeline.redefine`: take the feature out\nof the component it started.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "operation": {
      "anyOf": [
        {
          "$ref": "#/$defs/Operation"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the thickened bodies combine with existing ones. Default: new."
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
    "symmetric": {
      "default": null,
      "description": "True: half the thickness each side of the surface. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "targets": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "The bodies a join, cut or intersect works on, by name. Default: every body in the active\ncomponent."
    },
    "thickness": {
      "$ref": "#/$defs/LengthExpr",
      "description": "How thick, along each surface's normal; negative: against it."
    },
    "touching": {
      "anyOf": [
        {
          "$ref": "#/$defs/Touching"
        },
        {
          "type": "null"
        }
      ],
      "description": "What a join makes of pieces that share no face. Default: separate."
    }
  },
  "required": [
    "thickness",
    "bodies"
  ],
  "title": "ThickenParams",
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
bodies: [surface names]; thickness: expr (negative: against the normal); symmetric?: bool; operation?: new|join|cut|intersect|new_component (new_component: the new body in a new component under the active one, which stays active; the feature belongs to that component), component_name?: string (with new_component: the component's name; default Component1, Component2…), new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started); keep_removed?: bool (a cut only: each body the cut takes material from also gives a new body of that material; default false); targets?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_thicken",
  "id": "surface.thicken",
  "label": "Thicken",
  "panel": "CREATE",
  "params": "bodies: [surface names]; thickness: expr (negative: against the normal); symmetric?: bool; operation?: new|join|cut|intersect|new_component (new_component: the new body in a new component under the active one, which stays active; the feature belongs to that component), component_name?: string (with new_component: the component's name; default Component1, Component2…), new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started); keep_removed?: bool (a cut only: each body the cut takes material from also gives a new body of that material; default false); targets?",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SURFACE"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/surface.thicken.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/surface.thicken.md) | unchanged | input: modified, output: modified |
| [0.54.1](../../0.54.1/commands/surface.thicken.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/surface.thicken.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/surface.thicken.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/surface.thicken.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/surface.thicken.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/surface.thicken.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/surface.thicken.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/surface.thicken.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/surface.thicken.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
