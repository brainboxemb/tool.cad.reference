{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sheet",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "sheet.jog",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/sheet.jog.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/sheet.jog.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/sheet.jog.json)

## Input JSON Schema

Jog a sheet: an offset step across a flat panel, two bends and a straight wall in one feature, along a sketch line (followed when the sketch changes) or two points. The bend zones come out of the sheet, so the flat pattern keeps its size. An offset too small for the two bends is refused with the smallest that fits. \`participants\` changes nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` offset ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) | Yes | The height of the step, measured as \`measure\` says. |  |
| ` angle ` | [` AngleExpr `](#input-json-schema-type-angleexpr) \| ` null ` | No | The angle of both bends. Default: 90 deg. |  |
| ` body ` | ` string \| null ` | No | The sheet metal body. Default: the sheet with an edge nearest the line's middle. | default: ` null ` |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` curve ` | ` string \| null ` | No | The jog line: a line of \`sketch\`, by id. Required unless \`points\` is given; ignored then. | default: ` null ` |
| ` fixed ` | [` FixedPoint `](#input-json-schema-type-fixedpoint) | No | A point on the side that stays, on the sheet. The jog is made with the side it lies on, kept in \`stays\`; a point off the sheet is refused. Ignored where \`stays\` is given. |  |
| ` flip ` | ` boolean \| null ` | No | Step the other way. Default: false. | default: ` null ` |
| ` measure ` | [` JogMeasure `](#input-json-schema-type-jogmeasure) \| ` null ` | No | What the offset is measured between. Default: outside. |  |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` points ` | [` FoldPoints `](#input-json-schema-type-foldpoints) | No | The jog line's two ends, instead of \`sketch\` and \`curve\`. |  |
| ` position ` | [` JogPosition `](#input-json-schema-type-jogposition) \| ` null ` | No | Where the line sits in the jog, from the line toward the side that moves. Default: start. |  |
| ` radius ` | [` LengthExpr `](#input-json-schema-type-lengthexpr) \| ` null ` | No | The inner radius of both bends. Default: the sheet's rule's. |  |
| ` sketch ` | [` SketchRef `](#input-json-schema-type-sketchref) | No | The sketch holding the jog line, by id or name. Required unless \`points\` is given; ignored then. |  |
| ` stays ` | [` FoldStays `](#input-json-schema-type-foldstays) \| ` null ` | No | The side of the jog line that stays put: left or right of the line as drawn, seen from the sheet's surface. Decided once, as the jog is made, and kept with it. Default: the side \`fixed\` lies on, else the side with more of the sheet joined to it. |  |


### Structure: ` angle `

- ` anyOf 1 ` — [` AngleExpr `](#input-json-schema-type-angleexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` measure `

- ` anyOf 1 ` — [` JogMeasure `](#input-json-schema-type-jogmeasure)
- ` anyOf 2 ` — ` null `

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` position `

- ` anyOf 1 ` — [` JogPosition `](#input-json-schema-type-jogposition)
- ` anyOf 2 ` — ` null `

### Structure: ` radius `

- ` anyOf 1 ` — [` LengthExpr `](#input-json-schema-type-lengthexpr)
- ` anyOf 2 ` — ` null `

### Structure: ` stays `

- ` anyOf 1 ` — [` FoldStays `](#input-json-schema-type-foldstays)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type AngleExpr

` number ` \| ` string `

An angle: a number of degrees, or an expression such as "30 deg" or "a / 2".

- ` anyOf 1 ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` string `: minLength: ` 1 `; maxLength: ` 4096 `; pattern: ` "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]" `

#### Input JSON Schema type FixedPoint

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type FoldPoints

` array ` of ([` Point3 `](#input-json-schema-type-point3))

The fold line's two ends, in mm. minItems: ` 2 `; maxItems: ` 2 `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3)

#### Input JSON Schema type FoldStays

` string `

left or right of the fold line as drawn, seen from the sheet's surface, in any case. pattern: ` "^([Ll][Ee][Ff][Tt]\|[Rr][Ii][Gg][Hh][Tt])$" `


#### Input JSON Schema type JogMeasure

` string `

outside (outer face to outer face), inside (inner face to inner face) or faces (a face to the same face), in any case. pattern: ` "^([Oo][Uu][Tt][Ss][Ii][Dd][Ee]\|[Ii][Nn][Ss][Ii][Dd][Ee]\|[Ff][Aa][Cc][Ee][Ss])$" `


#### Input JSON Schema type JogPosition

` string `

start, middle or end of the jog, from the line toward the side that moves, in any case. pattern: ` "^([Ss][Tt][Aa][Rr][Tt]\|[Mm][Ii][Dd][Dd][Ll][Ee]\|[Ee][Nn][Dd])$" `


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

#### Input JSON Schema type SketchRef

` number \| string `

A sketch's feature id (a number) or its name.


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
    "FixedPoint": {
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
    "FoldPoints": {
      "description": "The fold line's two ends, in mm.",
      "items": {
        "$ref": "#/$defs/Point3"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "FoldStays": {
      "description": "left or right of the fold line as drawn, seen from the sheet's surface, in any case.",
      "pattern": "^([Ll][Ee][Ff][Tt]|[Rr][Ii][Gg][Hh][Tt])$",
      "type": "string"
    },
    "JogMeasure": {
      "description": "outside (outer face to outer face), inside (inner face to inner face) or faces (a face to the same face), in any case.",
      "pattern": "^([Oo][Uu][Tt][Ss][Ii][Dd][Ee]|[Ii][Nn][Ss][Ii][Dd][Ee]|[Ff][Aa][Cc][Ee][Ss])$",
      "type": "string"
    },
    "JogPosition": {
      "description": "start, middle or end of the jog, from the line toward the side that moves, in any case.",
      "pattern": "^([Ss][Tt][Aa][Rr][Tt]|[Mm][Ii][Dd][Dd][Ll][Ee]|[Ee][Nn][Dd])$",
      "type": "string"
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
    "SketchRef": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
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
  "description": "Jog a sheet: an offset step across a flat panel, two bends and a straight wall in one feature,\nalong a sketch line (followed when the sketch changes) or two points. The bend zones come out\nof the sheet, so the flat pattern keeps its size. An offset too small for the two bends is\nrefused with the smallest that fits. `participants` changes nothing.",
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
      "description": "The angle of both bends. Default: 90 deg."
    },
    "body": {
      "default": null,
      "description": "The sheet metal body. Default: the sheet with an edge nearest the line's middle.",
      "type": [
        "string",
        "null"
      ]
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
    "curve": {
      "default": null,
      "description": "The jog line: a line of `sketch`, by id. Required unless `points` is given; ignored then.",
      "type": [
        "string",
        "null"
      ]
    },
    "fixed": {
      "$ref": "#/$defs/FixedPoint",
      "description": "A point on the side that stays, on the sheet. The jog is made with the side it lies on,\nkept in `stays`; a point off the sheet is refused. Ignored where `stays` is given."
    },
    "flip": {
      "default": null,
      "description": "Step the other way. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "measure": {
      "anyOf": [
        {
          "$ref": "#/$defs/JogMeasure"
        },
        {
          "type": "null"
        }
      ],
      "description": "What the offset is measured between. Default: outside."
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "offset": {
      "$ref": "#/$defs/LengthExpr",
      "description": "The height of the step, measured as `measure` says."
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
    "points": {
      "$ref": "#/$defs/FoldPoints",
      "description": "The jog line's two ends, instead of `sketch` and `curve`."
    },
    "position": {
      "anyOf": [
        {
          "$ref": "#/$defs/JogPosition"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where the line sits in the jog, from the line toward the side that moves. Default: start."
    },
    "radius": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "The inner radius of both bends. Default: the sheet's rule's."
    },
    "sketch": {
      "$ref": "#/$defs/SketchRef",
      "description": "The sketch holding the jog line, by id or name. Required unless `points` is given;\nignored then."
    },
    "stays": {
      "anyOf": [
        {
          "$ref": "#/$defs/FoldStays"
        },
        {
          "type": "null"
        }
      ],
      "description": "The side of the jog line that stays put: left or right of the line as drawn, seen from the\nsheet's surface. Decided once, as the jog is made, and kept with it. Default: the side\n`fixed` lies on, else the side with more of the sheet joined to it."
    }
  },
  "required": [
    "offset"
  ],
  "title": "JogParams",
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
line: sketch + curve (a sketch line across a flat panel; followed when the sketch changes) or points: [[x,y,z], [x,y,z]]; offset: expr (the height of the step); measure?: outside|inside|faces (what the offset is measured between: outer face to outer face, inner face to inner face, or a face to the same face; default outside); angle? (default 90 deg, both bends); radius? (default: rule); position?: start|middle|end (where the line sits in the jog, from the line toward the side that moves; default start); stays?: left|right (the side of the line as drawn that stays, seen from the sheet's surface) or fixed?: [x,y,z] on the sheet, on that side (default: the side with more of the sheet joined to it; decided once, as the jog is made, and kept); flip? (step the other way); body? - two bends and a straight wall in one feature; an offset too small for the bends is refused with the smallest that fits
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "jog",
  "id": "sheet.jog",
  "label": "Jog",
  "panel": "CREATE",
  "params": "line: sketch + curve (a sketch line across a flat panel; followed when the sketch changes) or points: [[x,y,z], [x,y,z]]; offset: expr (the height of the step); measure?: outside|inside|faces (what the offset is measured between: outer face to outer face, inner face to inner face, or a face to the same face; default outside); angle? (default 90 deg, both bends); radius? (default: rule); position?: start|middle|end (where the line sits in the jog, from the line toward the side that moves; default start); stays?: left|right (the side of the line as drawn that stays, seen from the sheet's surface) or fixed?: [x,y,z] on the sheet, on that side (default: the side with more of the sheet joined to it; decided once, as the jog is made, and kept); flip? (step the other way); body? - two bends and a straight wall in one feature; an offset too small for the bends is refused with the smallest that fits",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SHEET METAL"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/sheet.jog.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/sheet.jog.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
