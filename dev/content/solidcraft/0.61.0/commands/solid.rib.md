{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "solid.rib",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/solid.rib.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/solid.rib.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/solid.rib.json)

## Input JSON Schema

Add a rib or a web, thin walls from open sketch curves grown until they meet the part. A rib (\`solid.rib\`) is one wall along a chain of curves, in order; a web (\`solid.web\`) is one wall along each curve. It joins the part. One undo step.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` curves ` | ` string ` \| ` array ` of (` string `) | Yes | The sketch's open curves, by id: 1 to 1000. |  |
| ` thickness ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | The wall's thickness: across the sketch plane, or across the curves with \`direction: normal\`. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` depth ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | How far the wall grows. Default: until it meets the part. |  |
| ` direction ` | [` RibDirectionParam `](#input-json-schema-type-ribdirectionparam) \| ` null ` | No |  |  |
| ` extend ` | ` boolean \| null ` | No | True: the curves' open ends run on in their own direction until they meet the part, so the wall reaches the face beyond them. Default: false. | default: ` null ` |
| ` flip ` | ` boolean \| null ` | No | True: the wall grows to the other side of the curves. Default: false. | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` sketch ` | [` IdOrName `](#input-json-schema-type-idorname) | No | The sketch, by id or name. Default: the active sketch, else the last one. |  |
| ` symmetric ` | ` boolean \| null ` | No | True: the wall grows to both sides of the curves (with \`direction: normal\`, to both sides of the sketch plane), each to the next face or \`depth\`. Default: false, one side. | default: ` null ` |
| ` touching ` | [` Touching `](#input-json-schema-type-touching) \| ` null ` | No | What the join makes of pieces that share no face. Default: separate. |  |
| ` whole_curves ` | ` boolean \| null ` | No | Default true: across the plane, the wall's side along its curves follows them exactly, one face per spline or ellipse (and the far side too with a depth the part does not cut short). False: both sides follow samples of the curves, as ribs saved before it keep. | default: ` null ` |


### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` curves `

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): minItems: ` 1 `; maxItems: ` 1000 `
    - ` Array item ` — ` string `

### Structure: ` depth `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` direction `

- ` anyOf 1 ` — [` RibDirectionParam `](#input-json-schema-type-ribdirectionparam)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` touching `

- ` anyOf 1 ` — [` Touching `](#input-json-schema-type-touching)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type IdOrName

` number \| string `

A feature's id (a number) or its name.


#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type RibDirectionParam

` string `

Which way the wall grows from the curves: in\_plane (the default; plane is an alias), across the sketch plane, or normal, along the sketch plane's normal. Matching ignores case. enum: ` ["in_plane", "plane", "normal"] `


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
    "RibDirectionParam": {
      "description": "Which way the wall grows from the curves: in_plane (the default; plane is an alias), across the sketch plane, or normal, along the sketch plane's normal. Matching ignores case.",
      "enum": [
        "in_plane",
        "plane",
        "normal"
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
  "description": "Add a rib or a web, thin walls from open sketch curves grown until they meet the part. A rib\n(`solid.rib`) is one wall along a chain of curves, in order; a web (`solid.web`) is one wall\nalong each curve. It joins the part. One undo step.",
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
    "curves": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "items": {
            "type": "string"
          },
          "maxItems": 1000,
          "minItems": 1,
          "type": "array"
        }
      ],
      "description": "The sketch's open curves, by id: 1 to 1000."
    },
    "depth": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far the wall grows. Default: until it meets the part."
    },
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/RibDirectionParam"
        },
        {
          "type": "null"
        }
      ]
    },
    "extend": {
      "default": null,
      "description": "True: the curves' open ends run on in their own direction until they meet the part, so\nthe wall reaches the face beyond them. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "flip": {
      "default": null,
      "description": "True: the wall grows to the other side of the curves. Default: false.",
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
    "sketch": {
      "$ref": "#/$defs/IdOrName",
      "description": "The sketch, by id or name. Default: the active sketch, else the last one."
    },
    "symmetric": {
      "default": null,
      "description": "True: the wall grows to both sides of the curves (with `direction: normal`, to both sides\nof the sketch plane), each to the next face or `depth`. Default: false, one side.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "thickness": {
      "$ref": "#/$defs/LengthExpr",
      "description": "The wall's thickness: across the sketch plane, or across the curves with `direction:\nnormal`."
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
      "description": "What the join makes of pieces that share no face. Default: separate."
    },
    "whole_curves": {
      "default": null,
      "description": "Default true: across the plane, the wall's side along its curves follows them exactly,\none face per spline or ellipse (and the far side too with a depth the part does not cut\nshort). False: both sides follow samples of the curves, as ribs saved before it keep.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "thickness",
    "curves"
  ],
  "title": "RibParams",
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
sketch, curves: [open curve ids, in order]; thickness (across the sketch plane, or across the curves when normal); depth? (default: to the next face); flip?: bool (fill to the other side); direction?: in_plane|normal (grow across the sketch plane, the default, or along its normal); extend?: bool (run the curves' open ends on to the body; default false); whole_curves?: bool (default true: in the plane, the wall's side along the curves follows them exactly, one face per spline or ellipse, and the far side too with a depth the body does not cut short; along the normal, both sides are the curves' exact offsets, one face per spline or ellipse on each side; false: they follow samples of the curves, as ribs saved before it keep); symmetric?: bool (grow to both sides of the curves, or of the sketch plane with direction normal; default false)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "rib",
  "id": "solid.rib",
  "label": "Rib",
  "panel": "CREATE",
  "params": "sketch, curves: [open curve ids, in order]; thickness (across the sketch plane, or across the curves when normal); depth? (default: to the next face); flip?: bool (fill to the other side); direction?: in_plane|normal (grow across the sketch plane, the default, or along its normal); extend?: bool (run the curves' open ends on to the body; default false); whole_curves?: bool (default true: in the plane, the wall's side along the curves follows them exactly, one face per spline or ellipse, and the far side too with a depth the body does not cut short; along the normal, both sides are the curves' exact offsets, one face per spline or ellipse on each side; false: they follow samples of the curves, as ribs saved before it keep); symmetric?: bool (grow to both sides of the curves, or of the sketch plane with direction normal; default false)",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/solid.rib.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/solid.rib.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/solid.rib.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/solid.rib.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/solid.rib.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/solid.rib.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/solid.rib.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.rib.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/solid.rib.md) | metadata changed | input: modified |
| [0.43.0](../../0.43.0/commands/solid.rib.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/solid.rib.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
