{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sheet",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "sheet.convert",
  "type": "reference",
  "url": "/solidcraft/0.77.0/commands/sheet.convert.html"
}

[Registry JSON](../../../../solidcraft/0.77.0/commands/sheet.convert.json) · [Exact engine.describe JSON](../../../../solidcraft/0.77.0/describe/sheet.convert.json)

## Input JSON Schema

Convert to Sheet Metal (#6748): surfaces become the rule's sheet. The surfaces are the faces of a solid or a surface body: every face but the \`skip\`ped ones, or with \`face\` (and \`faces\`) those and every face a bend joins to them, each a panel however thin the body (Recognize reads a body that is sheet metal already). The sharp edges at \`bends\` become bends, and every other sharp edge between two faces of the sheet is cut open with the rule's gap; a cylinder modelled between two planes is a bend, and other cylinders and cones are rolls. The faces of a recess picked to \`engrave\` are a pocket of the panel round it. The thickness, radius and reliefs are the rule's, whatever the body's; the material lies on the faces' \`direction\` side, and panels whose material would overlap are refused. \`participants\` changes nothing.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` body ` | ` string ` | Yes | The body to convert: a solid or a surface body. |  |
| ` bends ` | [` SheetPoints `](#input-json-schema-type-sheetpoints) \| ` null ` | No | The sharp edges that become bends of the rule's radius at their virtual sharp. A point on a bend modelled with its radius (a cylinder tangent to two flat faces) picks that bend. Default: none. |  |
| ` body_name ` | ` string \| null ` | No | The new body's name. | default: ` null ` |
| ` body_names ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | Names for the new bodies, in order. |  |
| ` direction ` | [` MaterialSide `](#input-json-schema-type-materialside) \| ` null ` | No | The side of the faces the material lies on: inside (default) or outside. |  |
| ` engrave ` | ` array \| null ` | No | The walls and floors of recesses in faces of the sheet, kept as engravings: each recess a pocket of the panel round it, as deep as its floor lies, not panels of its own. Default: none (a recess's faces are panels). |  |
| ` face ` | [` FaceRef `](#input-json-schema-type-faceref) \| ` null ` | No | A face of the sheet: the sheet is this face, \`faces\`, and every face a bend joins to them. Default: every face but \`skip\`. |  |
| ` faces ` | ` array \| null ` | No | More faces of the sheet, with \`face\`. |  |
| ` keep_body ` | ` boolean \| null ` | No | Keep the body as it was and make the sheet a new body beside it, so one body can be the template for several sheets. Default: false (the body becomes the sheet). | default: ` null ` |
| ` name ` | ` string \| null ` | No | The feature's name in the timeline. | default: ` null ` |
| ` participants ` | [` StringList `](#input-json-schema-type-stringlist) \| ` null ` | No | The bodies taking part, each an existing body or \`\*\`; what that changes depends on the feature. |  |
| ` rule ` | ` string \| null ` | No | The sheet metal rule, by name. Default: the active rule. | default: ` null ` |
| ` skip ` | ` array \| null ` | No | The faces left out of the sheet, where no face is picked. |  |


### Structure: ` bends `

- ` anyOf 1 ` — [` SheetPoints `](#input-json-schema-type-sheetpoints)
- ` anyOf 2 ` — ` null `

### Structure: ` body_names `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` direction `

- ` anyOf 1 ` — [` MaterialSide `](#input-json-schema-type-materialside)
- ` anyOf 2 ` — ` null `

### Structure: ` engrave `

- ` Array item ` — [` FaceRef `](#input-json-schema-type-faceref)

### Structure: ` face `

- ` anyOf 1 ` — [` FaceRef `](#input-json-schema-type-faceref)
- ` anyOf 2 ` — ` null `

### Structure: ` faces `

- ` Array item ` — [` FaceRef `](#input-json-schema-type-faceref)

### Structure: ` participants `

- ` anyOf 1 ` — [` StringList `](#input-json-schema-type-stringlist)
- ` anyOf 2 ` — ` null `

### Structure: ` skip `

- ` Array item ` — [` FaceRef `](#input-json-schema-type-faceref)

### Referenced types

#### Input JSON Schema type FaceRef

[` Point3 `](#input-json-schema-type-point3) \| ` object ` \| ` string `

A face: a point in mm on it (\[x, y, z\], \{"x", "y", "z"\} or \{"point": \[x, y, z\]\}), or its name as model.faces lists it (at most 512 bytes of UTF-8).

- ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
- ` anyOf 2 ` — ` object `
    - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)
- ` anyOf 3 ` — ` string `: minLength: ` 1 `; maxLength: ` 512 `

#### Input JSON Schema type MaterialSide

` string `

inside or outside, in any case. pattern: ` "^([Ii][Nn][Ss][Ii][Dd][Ee]\|[Oo][Uu][Tt][Ss][Ii][Dd][Ee])$" `


#### Input JSON Schema type Point3

` array ` of (` number `) \| ` object `

A point in mm: \[x, y, z\] or \{"x", "y", "z"\}.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
- ` anyOf 2 ` — ` object `
    - ` x ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` y ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `
    - ` z ` — ` number ` (required in this object): exclusiveMinimum: ` -1000000000.0 `; exclusiveMaximum: ` 1000000000.0 `

#### Input JSON Schema type SheetPoints

` array ` of ([` Point3 `](#input-json-schema-type-point3) \| ` object `)

Points in mm on sheet edges, 1 to 1000: each \[x, y, z\], \{"x", "y", "z"\} or \{"point": \[x, y, z\]\}. minItems: ` 1 `; maxItems: ` 1000 `

- ` Array item ` — [` Point3 `](#input-json-schema-type-point3) \| ` object `
    - ` anyOf 1 ` — [` Point3 `](#input-json-schema-type-point3)
    - ` anyOf 2 ` — ` object `
        - ` point ` — [` Point3 `](#input-json-schema-type-point3) (required in this object)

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
    "FaceRef": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "properties": {
            "point": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "point"
          ],
          "type": "object"
        },
        {
          "maxLength": 512,
          "minLength": 1,
          "type": "string"
        }
      ],
      "description": "A face: a point in mm on it ([x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}), or its name as model.faces lists it (at most 512 bytes of UTF-8)."
    },
    "MaterialSide": {
      "description": "inside or outside, in any case.",
      "pattern": "^([Ii][Nn][Ss][Ii][Dd][Ee]|[Oo][Uu][Tt][Ss][Ii][Dd][Ee])$",
      "type": "string"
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
    "SheetPoints": {
      "description": "Points in mm on sheet edges, 1 to 1000: each [x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}.",
      "items": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "properties": {
              "point": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "point"
            ],
            "type": "object"
          }
        ]
      },
      "maxItems": 1000,
      "minItems": 1,
      "type": "array"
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
  "description": "Convert to Sheet Metal (#6748): surfaces become the rule's sheet. The surfaces are the faces\nof a solid or a surface body: every face but the `skip`ped ones, or with `face` (and `faces`)\nthose and every face a bend joins to them, each a panel however thin the body (Recognize reads\na body that is sheet metal already). The sharp edges at `bends` become bends, and every other\nsharp edge between two faces of the sheet is cut open with the rule's gap; a cylinder modelled\nbetween two planes is a bend, and other cylinders and cones are rolls. The faces of a recess\npicked to `engrave` are a pocket of the panel round it. The thickness, radius and reliefs are\nthe rule's, whatever the body's; the material lies on the faces' `direction` side, and panels\nwhose material would overlap are refused. `participants` changes nothing.",
  "properties": {
    "bends": {
      "anyOf": [
        {
          "$ref": "#/$defs/SheetPoints"
        },
        {
          "type": "null"
        }
      ],
      "description": "The sharp edges that become bends of the rule's radius at their virtual sharp. A point on\na bend modelled with its radius (a cylinder tangent to two flat faces) picks that bend.\nDefault: none."
    },
    "body": {
      "description": "The body to convert: a solid or a surface body.",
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
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/MaterialSide"
        },
        {
          "type": "null"
        }
      ],
      "description": "The side of the faces the material lies on: inside (default) or outside."
    },
    "engrave": {
      "description": "The walls and floors of recesses in faces of the sheet, kept as engravings: each recess a\npocket of the panel round it, as deep as its floor lies, not panels of its own. Default:\nnone (a recess's faces are panels).",
      "items": {
        "$ref": "#/$defs/FaceRef"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "face": {
      "anyOf": [
        {
          "$ref": "#/$defs/FaceRef"
        },
        {
          "type": "null"
        }
      ],
      "description": "A face of the sheet: the sheet is this face, `faces`, and every face a bend joins to them.\nDefault: every face but `skip`."
    },
    "faces": {
      "description": "More faces of the sheet, with `face`.",
      "items": {
        "$ref": "#/$defs/FaceRef"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "keep_body": {
      "default": null,
      "description": "Keep the body as it was and make the sheet a new body beside it, so one body can be the\ntemplate for several sheets. Default: false (the body becomes the sheet).",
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
    "rule": {
      "default": null,
      "description": "The sheet metal rule, by name. Default: the active rule.",
      "type": [
        "string",
        "null"
      ]
    },
    "skip": {
      "description": "The faces left out of the sheet, where no face is picked.",
      "items": {
        "$ref": "#/$defs/FaceRef"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "required": [
    "body"
  ],
  "title": "ConvertParams",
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

### Structure: ` picks `

- ` Array item ` — [` PickedEdge `](#output-json-schema-type-pickededge)

### Structure: ` removed_bodies `

- ` Array item ` — ` string `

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
  "title": "FeatureResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
body (a solid or a surface body); rule?; bends?: [[x,y,z] on sharp edges]. (#6748) surfaces become the rule's sheet, its thickness, radius and reliefs whatever the body's: every face of the body but skip?: [faces left out, as points or names], each a panel however thin the body (a thin plate is six panels; sheet.recognize reads a body that is sheet metal already as one sheet); or, with face?: [x,y,z] on a face or its name from model.faces, and faces?: [more faces], those faces and every face a bend joins to them. No face is fixed. A cylinder or cone is a roll at its own radius, and a bend modelled with its radius is a bend (pick it on its roll); every sharp edge between two faces of the sheet is cut open with the rule's gap but the `bends`; a ring of bends that doesn't close (a tube's walls) is refused, one that does (strips bent alike, side by side between two panels) is not; the faces' holes become cut-outs, but engrave?: [the walls and floor of a recess in a face] makes that recess a pocket of the face's panel, as deep as its floor lies; panels whose material would overlap are refused, naming them; direction?: inside (default) | outside (the side of the faces the material lies on). The folded sheet takes the body's place as a body of its own, named after the body, and sheet.flat_pattern shows its flat; keep_body?: bool (true: the body stays beside the sheet, which takes the next free name, `Block (2)`, so one body can be the template for several sheets; default false). Turning it off or on later never renames the sheet; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "convert_sheet",
  "id": "sheet.convert",
  "label": "Convert to Sheet Metal",
  "panel": "CREATE",
  "params": "body (a solid or a surface body); rule?; bends?: [[x,y,z] on sharp edges]. (#6748) surfaces become the rule's sheet, its thickness, radius and reliefs whatever the body's: every face of the body but skip?: [faces left out, as points or names], each a panel however thin the body (a thin plate is six panels; sheet.recognize reads a body that is sheet metal already as one sheet); or, with face?: [x,y,z] on a face or its name from model.faces, and faces?: [more faces], those faces and every face a bend joins to them. No face is fixed. A cylinder or cone is a roll at its own radius, and a bend modelled with its radius is a bend (pick it on its roll); every sharp edge between two faces of the sheet is cut open with the rule's gap but the `bends`; a ring of bends that doesn't close (a tube's walls) is refused, one that does (strips bent alike, side by side between two panels) is not; the faces' holes become cut-outs, but engrave?: [the walls and floor of a recess in a face] makes that recess a pocket of the face's panel, as deep as its floor lies; panels whose material would overlap are refused, naming them; direction?: inside (default) | outside (the side of the faces the material lies on). The folded sheet takes the body's place as a body of its own, named after the body, and sheet.flat_pattern shows its flat; keep_body?: bool (true: the body stays beside the sheet, which takes the next free name, `Block (2)`, so one body can be the template for several sheets; default false). Turning it off or on later never renames the sheet; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [
    {
      "group": "Modify",
      "in_menu": true,
      "label": "Convert to Sheet Metal",
      "tab": "Model"
    },
    {
      "group": "Create",
      "in_menu": true,
      "label": "Convert to Sheet Metal",
      "tab": "Sheet Metal"
    }
  ],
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
| 0.77.0 (current) | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | output: modified |
| 0.56.0 | metadata changed | input: modified, output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | metadata changed | input: modified |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
