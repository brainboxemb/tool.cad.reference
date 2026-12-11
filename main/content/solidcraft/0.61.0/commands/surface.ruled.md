{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "surface.ruled",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/surface.ruled.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/surface.ruled.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/surface.ruled.json)

## Input JSON Schema

Make a surface body: a strip that reaches \`distance\` out from a chain of a body's edges, along rulings set by \`mode\`. A constant ruling, or one keeping its angle to an arc's axis, gives an exact plane, cylinder or cone; where the rulings turn freely along an edge, the strip is the exact ruled surface to a far curve of its own.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body whose edges the strip starts from, by name. |  |
| ` distance ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | How far the strip reaches from the edges. |  |
| ` edges ` | [` RuledEdges `](#input-json-schema-type-rulededges) | Yes |  |  |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | Angle mode: the rulings' angle from \`direction\`, else from the face's normal, turned away from the face (90 deg from the normal is tangent). Required in angle mode; read in no other. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` corners ` | [` RuledCornersParam `](#input-json-schema-type-ruledcornersparam) \| ` null ` | No |  |  |
| ` direction ` | [` Direction3 `](#input-json-schema-type-direction3) \| ` null ` | No |  |  |
| ` face ` | [` Point3 `](#input-json-schema-type-point3) \| ` null ` | No |  |  |
| ` far ` | [` RuledFar `](#input-json-schema-type-ruledfar) \| ` null ` | No |  |  |
| ` flip ` | ` boolean \| null ` | No | Make the strip on the other side. Default: false. | default: ` null ` |
| ` mode ` | [` RuledModeParam `](#input-json-schema-type-ruledmodeparam) \| ` null ` | No |  |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` stays_surface ` | ` boolean \| null ` | No | A result whose shells close stays a surface body, which Stitch makes a solid. Default: true. False makes a solid of it, as features saved before it keep. | default: ` null ` |


### Structure: ` angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` corners `

- ` anyOf 1 ` — [` RuledCornersParam `](#input-json-schema-type-ruledcornersparam)
- ` anyOf 2 ` — ` null `

### Structure: ` direction `

- ` anyOf 1 ` — [` Direction3 `](#input-json-schema-type-direction3): Direction mode: the rulings' direction; angle mode: the reference the angle is measured from (a pull direction for a draft). Not zero. Required in direction mode; read in no other mode but angle.
- ` anyOf 2 ` — ` null `

### Structure: ` face `

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3): A point in mm on the face the rulings' directions come from. Default: the face beside the most picked edges.
- ` anyOf 2 ` — ` null `

### Structure: ` far `

- ` anyOf 1 ` — [` RuledFar `](#input-json-schema-type-ruledfar)
- ` anyOf 2 ` — ` null `

### Structure: ` mode `

- ` anyOf 1 ` — [` RuledModeParam `](#input-json-schema-type-ruledmodeparam)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Direction3

` array ` of (` number `) \| ` object `

A direction: \[x, y, z\] or \{"x", "y", "z"\}. Only which way it points counts, so it has no unit.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type LengthExpr

` number ` \| ` string `

A length: a number in the design's length unit, or an expression such as "w / 2" or "30 mm".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type RuledCornersParam

` string `

How the strip turns the chain's sharp corners: mitre (the default; miter is an alias) or round. Inside corners are always cut back. Matching ignores case. enum: ` ["mitre", "miter", "round"] `


#### Input JSON Schema type RuledEdges

` array ` of ([` Point3 `](#input-json-schema-type-point3))

Points in mm on a chain of the body's edges, open or closed: 1 to 10,000. minItems: ` 1 `; maxItems: ` 10000 `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

#### Input JSON Schema type RuledFar

` array ` of (` null ` \| ` array ` of ([` Point3 `](#input-json-schema-type-point3)))

A free strip's far-curve handles, per chain edge in order: null for the default curve, or the interior control points in mm, as the default curve's handles list them. maxItems: ` 10000 `

- ` Array item ` — ` null ` \| ` array ` of ([` Point3 `](#input-json-schema-type-point3))
    - ` anyOf 1 ` — ` null `
    - ` anyOf 2 ` — ` array ` of ([` Point3 `](#input-json-schema-type-point3)): maxItems: ` 100000 `
        - ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

#### Input JSON Schema type RuledModeParam

` string `

Which way the rulings run from each edge: normal (the default: along the normal of the face beside the edge), tangent (continuing that face), angle (\`angle\` from \`direction\`, else from the face's normal, turned away from the face) or direction (along \`direction\`). Matching ignores case. enum: ` ["normal", "tangent", "angle", "direction"] `


#### Input JSON Schema type StringList

` string ` \| ` array ` of (` string `)

A name, or a list of names.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array ` of (` string `): maxItems: ` 10000 `
    - ` Array item ` — ` string `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AngleExpr": {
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
      "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
    },
    "Direction3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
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
    "Point3": {
      "anyOf": [
        {
          "items": {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "y": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "z": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            }
          },
          "required": [
            "x",
            "y",
            "z"
          ],
          "type": "object"
        }
      ],
      "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
    },
    "RuledCornersParam": {
      "description": "How the strip turns the chain's sharp corners: mitre (the default; miter is an alias) or round. Inside corners are always cut back. Matching ignores case.",
      "enum": [
        "mitre",
        "miter",
        "round"
      ],
      "type": "string"
    },
    "RuledEdges": {
      "description": "Points in mm on a chain of the body's edges, open or closed: 1 to 10,000.",
      "items": {
        "$ref": "#/$defs/Point3"
      },
      "maxItems": 10000,
      "minItems": 1,
      "type": "array"
    },
    "RuledFar": {
      "description": "A free strip's far-curve handles, per chain edge in order: null for the default curve, or the interior control points in mm, as the default curve's handles list them.",
      "items": {
        "anyOf": [
          {
            "type": "null"
          },
          {
            "items": {
              "$ref": "#/$defs/Point3"
            },
            "maxItems": 100000,
            "type": "array"
          }
        ]
      },
      "maxItems": 10000,
      "type": "array"
    },
    "RuledModeParam": {
      "description": "Which way the rulings run from each edge: normal (the default: along the normal of the face beside the edge), tangent (continuing that face), angle (`angle` from `direction`, else from the face's normal, turned away from the face) or direction (along `direction`). Matching ignores case.",
      "enum": [
        "normal",
        "tangent",
        "angle",
        "direction"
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
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Make a surface body: a strip that reaches `distance` out from a chain of a body's edges, along\nrulings set by `mode`. A constant ruling, or one keeping its angle to an arc's axis, gives an\nexact plane, cylinder or cone; where the rulings turn freely along an edge, the strip is the\nexact ruled surface to a far curve of its own.",
  "properties": {
    "angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Angle mode: the rulings' angle from `direction`, else from the face's normal, turned away\nfrom the face (90 deg from the normal is tangent). Required in angle mode; read in no\nother."
    },
    "body": {
      "description": "The body whose edges the strip starts from, by name.",
      "type": "string"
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
    "corners": {
      "anyOf": [
        {
          "$ref": "#/$defs/RuledCornersParam"
        },
        {
          "type": "null"
        }
      ]
    },
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/Direction3",
          "description": "Direction mode: the rulings' direction; angle mode: the reference the angle is measured from (a pull direction for a draft). Not zero. Required in direction mode; read in no other mode but angle."
        },
        {
          "type": "null"
        }
      ]
    },
    "distance": {
      "$ref": "#/$defs/LengthExpr",
      "description": "How far the strip reaches from the edges."
    },
    "edges": {
      "$ref": "#/$defs/RuledEdges"
    },
    "face": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3",
          "description": "A point in mm on the face the rulings' directions come from. Default: the face beside the most picked edges."
        },
        {
          "type": "null"
        }
      ]
    },
    "far": {
      "anyOf": [
        {
          "$ref": "#/$defs/RuledFar"
        },
        {
          "type": "null"
        }
      ]
    },
    "flip": {
      "default": null,
      "description": "Make the strip on the other side. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "mode": {
      "anyOf": [
        {
          "$ref": "#/$defs/RuledModeParam"
        },
        {
          "type": "null"
        }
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
    "stays_surface": {
      "default": null,
      "description": "A result whose shells close stays a surface body, which Stitch makes a solid. Default:\ntrue. False makes a solid of it, as features saved before it keep.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "body",
    "edges",
    "distance"
  ],
  "title": "SurfaceRuledParams",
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
body; edges: [[x,y,z]] (points on a chain of its edges, open or closed); distance: expr (how far the strip reaches); mode?: normal|tangent|angle|direction (default normal: along the normal of the face beside each edge; tangent: continuing it); angle?: expr (angle mode: from `direction`, else from the face's normal, turned away from the face; 90 deg from the normal is tangent); direction?: [x,y,z] (direction mode: the rulings; angle mode: the reference, e.g. a pull direction for a draft); face?: [x,y,z] (a point on the face the directions come from; default: the face beside the most picked edges); flip?: bool (the other side); corners?: mitre|round (sharp corners of the chain; inside corners are always cut back); far?: [null|[[x,y,z]]] (per chain edge, the interior control points of a free strip's far curve, as the default curve's handles list them; null: the default). A constant ruling, or one keeping its angle to an arc's axis, gives an exact plane, cylinder or cone; where the rulings turn freely along an edge, the strip is the exact ruled surface to a far curve of its own (from corner to corner, fair, near the rulings' ends). A new surface body; stays_surface?: bool (default true: a result whose shells close stays a surface body, which Stitch makes a solid; false: it becomes a solid, as features saved before it keep)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_ruled",
  "id": "surface.ruled",
  "label": "Ruled Surface",
  "panel": "CREATE",
  "params": "body; edges: [[x,y,z]] (points on a chain of its edges, open or closed); distance: expr (how far the strip reaches); mode?: normal|tangent|angle|direction (default normal: along the normal of the face beside each edge; tangent: continuing it); angle?: expr (angle mode: from `direction`, else from the face's normal, turned away from the face; 90 deg from the normal is tangent); direction?: [x,y,z] (direction mode: the rulings; angle mode: the reference, e.g. a pull direction for a draft); face?: [x,y,z] (a point on the face the directions come from; default: the face beside the most picked edges); flip?: bool (the other side); corners?: mitre|round (sharp corners of the chain; inside corners are always cut back); far?: [null|[[x,y,z]]] (per chain edge, the interior control points of a free strip's far curve, as the default curve's handles list them; null: the default). A constant ruling, or one keeping its angle to an arc's axis, gives an exact plane, cylinder or cone; where the rulings turn freely along an edge, the strip is the exact ruled surface to a far curve of its own (from corner to corner, fair, near the rulings' ends). A new surface body; stays_surface?: bool (default true: a result whose shells close stays a surface body, which Stitch makes a solid; false: it becomes a solid, as features saved before it keep)",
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
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/surface.ruled.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/surface.ruled.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/surface.ruled.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/surface.ruled.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/surface.ruled.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/surface.ruled.md) | metadata changed | input: modified |
| [0.49.0](../../0.49.0/commands/surface.ruled.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/surface.ruled.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/surface.ruled.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/surface.ruled.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/surface.ruled.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
