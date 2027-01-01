{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.hole_callout",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.hole_callout.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.hole_callout.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.hole_callout.json)

## Input JSON Schema

What a drawing's callout of one Hole feature's hole says, worked out from the model. Read-only: nothing is saved and nothing is placed on a sheet. Works with a drawing open or with none.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | [` HoleFeatureId `](#input-json-schema-type-holefeatureid) | Yes | The Hole feature's id. |  |
| ` count ` | [` CountPlaceParam `](#input-json-schema-type-countplaceparam) | No | Where the count of holes alike goes: \`before\` (the default, \`2× ⌀6 THRU\`) or \`after\` (\`⌀6 THRU (x2)\`). |  |
| ` decimals ` | [` HoleCalloutDecimals `](#input-json-schema-type-holecalloutdecimals) \| ` null ` | No | 0 to 6 (inches show at least 3). Default: 2, as a new dimension's. |  |
| ` language ` | ` string \| null ` | No | The content language of the words (\`THRU\`), a BCP 47 tag. Default: the open drawing's, else \`en\`. | default: ` null ` |
| ` point ` | ` string \| null ` | No | Its sketch point id, for a hole drilled at sketch points (one of the holes it drills). Default: none, for a hole placed by position or a Single hole. | default: ` null ` |
| ` units ` | ` string \| null ` | No | The length unit of the numbers, any of the expression unit table's (\`mm\`, \`in\`, \`yd\`, …). Default: the open drawing's fixed unit, else the design's. | default: ` null ` |


### Structure: ` decimals `

- ` anyOf 1 ` — [` HoleCalloutDecimals `](#input-json-schema-type-holecalloutdecimals)
- ` anyOf 2 ` — ` null `

### Referenced types

#### Input JSON Schema type CountPlaceParam

` "before" ` \| ` "after" `

Where a hole callout writes its count of holes alike, when more than one.

- ` oneOf 1 ` — ` "before" `: Before its first line: \`2× ⌀6 THRU\`.
- ` oneOf 2 ` — ` "after" `: After its first line: \`⌀6 THRU (x2)\`.

#### Input JSON Schema type HoleCalloutDecimals

` integer `

minimum: ` 0 `; maximum: ` 6 `


#### Input JSON Schema type HoleFeatureId

` integer `

The Hole feature's id. minimum: ` 1 `


### Exact Input JSON Schema

```json
{
  "$defs": {
    "CountPlaceParam": {
      "description": "Where a hole callout writes its count of holes alike, when more than one.",
      "oneOf": [
        {
          "const": "before",
          "description": "Before its first line: `2× ⌀6 THRU`.",
          "type": "string"
        },
        {
          "const": "after",
          "description": "After its first line: `⌀6 THRU (x2)`.",
          "type": "string"
        }
      ]
    },
    "HoleCalloutDecimals": {
      "maximum": 6,
      "minimum": 0,
      "type": "integer"
    },
    "HoleFeatureId": {
      "description": "The Hole feature's id.",
      "minimum": 1,
      "type": "integer"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What a drawing's callout of one Hole feature's hole says, worked out from the model. Read-only:\nnothing is saved and nothing is placed on a sheet. Works with a drawing open or with none.",
  "properties": {
    "count": {
      "$ref": "#/$defs/CountPlaceParam",
      "description": "Where the count of holes alike goes: `before` (the default, `2× ⌀6 THRU`) or `after`\n(`⌀6 THRU (x2)`)."
    },
    "decimals": {
      "anyOf": [
        {
          "$ref": "#/$defs/HoleCalloutDecimals"
        },
        {
          "type": "null"
        }
      ],
      "description": "0 to 6 (inches show at least 3). Default: 2, as a new dimension's."
    },
    "feature": {
      "$ref": "#/$defs/HoleFeatureId",
      "description": "The Hole feature's id."
    },
    "language": {
      "default": null,
      "description": "The content language of the words (`THRU`), a BCP 47 tag. Default: the open drawing's,\nelse `en`.",
      "type": [
        "string",
        "null"
      ]
    },
    "point": {
      "default": null,
      "description": "Its sketch point id, for a hole drilled at sketch points (one of the holes it drills).\nDefault: none, for a hole placed by position or a Single hole.",
      "type": [
        "string",
        "null"
      ]
    },
    "units": {
      "default": null,
      "description": "The length unit of the numbers, any of the expression unit table's (`mm`, `in`, `yd`,\n…). Default: the open drawing's fixed unit, else the design's.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature"
  ],
  "title": "CalloutParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.hole\_callout\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` hole ` | [` HoleResult `](#output-json-schema-type-holeresult) | Yes | The hole the call named. |  |
| ` status ` | ` string ` | Yes | \`resolved\`, \`suppressed\` (the feature is), \`failed\` (it did not evaluate; a later feature removed the hole, moved it some way other than \`solid.move\`, or changed its diameter or depth; or it is in sheet metal, not supported yet) or \`lost\` (the feature or the point is gone; never moved to another hole). A string with these values, as the sibling drawing replies' statuses are. |  |
| ` callout ` | [` CalloutValues `](#output-json-schema-type-calloutvalues) \| ` null ` | No | What it says, when resolved. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` lines ` | ` array \| null ` | No | The callout's text, one line each. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` reason ` | ` string \| null ` | No | Why it failed or is lost. |  |
| ` text ` | ` string \| null ` | No | The lines joined by newlines. |  |


### Structure: ` callout `

- ` anyOf 1 ` — [` CalloutValues `](#output-json-schema-type-calloutvalues)
- ` anyOf 2 ` — ` null `

### Structure: ` lines `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type CalloutValues

` object `

What the feature drills there, in mm and radians.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` count ` | ` integer ` | Yes | How many holes the callout counts: the feature's own (which may differ in extent; see \`extent\`) and the copies later patterns and mirrors of the feature made that read as this one does (same diameter, through or blind to the same depth below their own start face). | minimum: ` 0 `; format: ` "uint" ` |
| ` diameter ` | ` number ` | Yes | The drilled diameter (for a tapped hole, the tap drill). | format: ` "double" ` |
| ` direction ` | ` array ` of (` number `) | Yes | The drilling direction, into the material, in the frame of \`start\`. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` extent ` | [` ExtentResult `](#output-json-schema-type-extentresult) | Yes | This hole's extent. |  |
| ` form ` | [` FormResult `](#output-json-schema-type-formresult) | Yes | The hole's form at its top. |  |
| ` start ` | ` array ` of (` number `) | Yes | Where the hole starts, on the face it is drilled into, in the frame of the model as it is now (after a later \`solid.move\` of its body) and of the hole's own component. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` start_face ` | ` string ` | Yes | The name of that face, in the model before the hole (empty when it has none). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` hand ` | [` HandResult `](#output-json-schema-type-handresult) \| ` null ` | No | The tapped thread's hand, \`right\` or \`left\`: present with \`thread\`. |  |
| ` thread ` | ` string \| null ` | No | A tapped hole's thread by its standard designation (\`M8\`, \`M8x1\`, \`1/4-20 UNC\`, \`G 1/4\`), shown in place of the diameter with its class and hand (\`M22x1-6H-LH\`). |  |
| ` thread_class ` | ` string \| null ` | No | The tapped thread's tolerance class as the Hole feature keeps it (\`6H\`, \`2B\`), when it has one. |  |
| ` thread_depth ` | ` number \| null ` | No | The thread's depth when the feature gives it one, from the face the hole starts on as the blind depth is: the feature's own thread depth (which starts below any counterbore or countersink) plus that recess. Without one, the thread runs the hole's length. Present whenever the feature sets one; the text drops it when it reaches the hole's floor. | format: ` "double" ` |
| ` unlike ` | ` integer ` | No | How many copies read otherwise (another diameter, through where this is blind, blind to another depth): not in \`count\`. Absent when none. | minimum: ` 0 `; format: ` "uint" ` |


#### Output JSON Schema type ExtentResult

` object ` \| ` object `

How far a hole goes.

- ` oneOf 1 ` — ` object `: Through the material.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "through" ` (required in this object)
- ` oneOf 2 ` — ` object `: To this depth below its start face (to the shoulder of a drill point), in mm.
    - ` depth ` — ` number ` (required in this object): format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "blind" ` (required in this object)

#### Output JSON Schema type FormResult

` object ` \| ` object ` \| ` object ` \| ` object `

The hole's form at its top, in mm and radians.

- ` oneOf 1 ` — ` object `: A plain hole, flat at the bottom when blind.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "simple" ` (required in this object)
- ` oneOf 2 ` — ` object `: A drill point at the bottom of a blind hole.
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` tip_angle ` — ` number ` (required in this object): The drill point's included angle. format: ` "double" `
    - ` type ` — ` "drilled" ` (required in this object)
- ` oneOf 3 ` — ` object `: A counterbore at the top.
    - ` depth ` — ` number ` (required in this object): Its depth from the face the hole starts on. format: ` "double" `
    - ` diameter ` — ` number ` (required in this object): The counterbore's diameter. format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "counterbore" ` (required in this object)
- ` oneOf 4 ` — ` object `: A countersink at the top.
    - ` angle ` — ` number ` (required in this object): Its included angle. format: ` "double" `
    - ` diameter ` — ` number ` (required in this object): The countersink's diameter at the face the hole starts on. format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
    - ` type ` — ` "countersink" ` (required in this object)

#### Output JSON Schema type HandResult

` string `

Which way a tapped hole's thread turns. enum: ` ["right", "left"] `


#### Output JSON Schema type HoleResult

` object `

The hole a callout names, by its ids as given.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` feature ` | ` integer ` | Yes | The Hole feature's id. | minimum: ` 0 `; format: ` "uint64" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` point ` | ` string \| null ` | No | Its sketch point id, when the call named one. |  |


### Exact Output JSON Schema

```json
{
  "$defs": {
    "CalloutValues": {
      "description": "What the feature drills there, in mm and radians.",
      "properties": {
        "count": {
          "description": "How many holes the callout counts: the feature's own (which may differ in extent; see\n`extent`) and the copies later patterns and mirrors of the feature made that read as this\none does (same diameter, through or blind to the same depth below their own start face).",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "diameter": {
          "description": "The drilled diameter (for a tapped hole, the tap drill).",
          "format": "double",
          "type": "number"
        },
        "direction": {
          "description": "The drilling direction, into the material, in the frame of `start`.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "extent": {
          "$ref": "#/$defs/ExtentResult",
          "description": "This hole's extent."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "form": {
          "$ref": "#/$defs/FormResult",
          "description": "The hole's form at its top."
        },
        "hand": {
          "anyOf": [
            {
              "$ref": "#/$defs/HandResult"
            },
            {
              "type": "null"
            }
          ],
          "description": "The tapped thread's hand, `right` or `left`: present with `thread`."
        },
        "start": {
          "description": "Where the hole starts, on the face it is drilled into, in the frame of the model as it is\nnow (after a later `solid.move` of its body) and of the hole's own component.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "start_face": {
          "description": "The name of that face, in the model before the hole (empty when it has none).",
          "type": "string"
        },
        "thread": {
          "description": "A tapped hole's thread by its standard designation (`M8`, `M8x1`, `1/4-20 UNC`, `G 1/4`),\nshown in place of the diameter with its class and hand (`M22x1-6H-LH`).",
          "type": [
            "string",
            "null"
          ]
        },
        "thread_class": {
          "description": "The tapped thread's tolerance class as the Hole feature keeps it (`6H`, `2B`), when it has one.",
          "type": [
            "string",
            "null"
          ]
        },
        "thread_depth": {
          "description": "The thread's depth when the feature gives it one, from the face the hole starts on as the\nblind depth is: the feature's own thread depth (which starts below any counterbore or\ncountersink) plus that recess. Without one, the thread runs the hole's length.\nPresent whenever the feature sets one; the text drops it when it reaches the hole's floor.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "unlike": {
          "description": "How many copies read otherwise (another diameter, through where this is blind, blind to\nanother depth): not in `count`. Absent when none.",
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "count",
        "diameter",
        "extent",
        "form",
        "start",
        "start_face",
        "direction"
      ],
      "type": "object"
    },
    "ExtentResult": {
      "description": "How far a hole goes.",
      "oneOf": [
        {
          "description": "Through the material.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "through",
              "type": "string"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "description": "To this depth below its start face (to the shoulder of a drill point), in mm.",
          "properties": {
            "depth": {
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "blind",
              "type": "string"
            }
          },
          "required": [
            "type",
            "depth"
          ],
          "type": "object"
        }
      ]
    },
    "FormResult": {
      "description": "The hole's form at its top, in mm and radians.",
      "oneOf": [
        {
          "description": "A plain hole, flat at the bottom when blind.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "simple",
              "type": "string"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "description": "A drill point at the bottom of a blind hole.",
          "properties": {
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "tip_angle": {
              "description": "The drill point's included angle.",
              "format": "double",
              "type": "number"
            },
            "type": {
              "const": "drilled",
              "type": "string"
            }
          },
          "required": [
            "type",
            "tip_angle"
          ],
          "type": "object"
        },
        {
          "description": "A counterbore at the top.",
          "properties": {
            "depth": {
              "description": "Its depth from the face the hole starts on.",
              "format": "double",
              "type": "number"
            },
            "diameter": {
              "description": "The counterbore's diameter.",
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "counterbore",
              "type": "string"
            }
          },
          "required": [
            "type",
            "diameter",
            "depth"
          ],
          "type": "object"
        },
        {
          "description": "A countersink at the top.",
          "properties": {
            "angle": {
              "description": "Its included angle.",
              "format": "double",
              "type": "number"
            },
            "diameter": {
              "description": "The countersink's diameter at the face the hole starts on.",
              "format": "double",
              "type": "number"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            },
            "type": {
              "const": "countersink",
              "type": "string"
            }
          },
          "required": [
            "type",
            "diameter",
            "angle"
          ],
          "type": "object"
        }
      ]
    },
    "HandResult": {
      "description": "Which way a tapped hole's thread turns.",
      "enum": [
        "right",
        "left"
      ],
      "type": "string"
    },
    "HoleResult": {
      "description": "The hole a callout names, by its ids as given.",
      "properties": {
        "feature": {
          "description": "The Hole feature's id.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "Its sketch point id, when the call named one.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "feature"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.hole_callout` returns.",
  "properties": {
    "callout": {
      "anyOf": [
        {
          "$ref": "#/$defs/CalloutValues"
        },
        {
          "type": "null"
        }
      ],
      "description": "What it says, when resolved."
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "hole": {
      "$ref": "#/$defs/HoleResult",
      "description": "The hole the call named."
    },
    "lines": {
      "description": "The callout's text, one line each.",
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "reason": {
      "description": "Why it failed or is lost.",
      "type": [
        "string",
        "null"
      ]
    },
    "status": {
      "description": "`resolved`, `suppressed` (the feature is), `failed` (it did not evaluate; a later feature\nremoved the hole, moved it some way other than `solid.move`, or changed its diameter or\ndepth; or it is in sheet metal, not supported yet) or `lost` (the feature or the point is\ngone; never moved to another hole). A string with these values, as the sibling drawing\nreplies' statuses are.",
      "type": "string"
    },
    "text": {
      "description": "The lines joined by newlines.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "hole",
    "status"
  ],
  "title": "CalloutResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
feature: the Hole feature's id; point?: its sketch point id (one of the holes it drills at sketch points; none for a hole placed by position); units?: a length unit (mm, in, yd, …; default the open drawing's fixed unit, else the design's); decimals?: 0…6 (default 2; inches show at least 3); language?: the content language, a BCP 47 tag (default the open drawing's, else en), which a through hole's word follows; numbers take the open drawing's decimal mark (its profile's, as its dimensions'), else a point; count?: before (default, `2× ⌀6 THRU`) or after (`⌀6 THRU (x2)`), where the count of holes alike goes → hole: {feature, point?}; status: resolved | suppressed (the feature is) | failed (it did not evaluate; a later feature removed the hole, moved it some way other than solid.move, or changed its diameter or depth; or it is in sheet metal, not supported yet) | lost (the feature or the point is gone; never moved to another hole); reason? (failed, lost); callout? {count (holes the feature drills and the copies of them, made by later patterns and mirrors, that read alike), unlike? (copies that read otherwise, not counted), diameter (the drilled one), thread? (its standard designation: M8x1, a coarse one without its pitch, M8), thread_class? (the feature's, such as 6H or 2B), hand? (right | left, with thread; the text writes the thread as ISO 965-1 and ASME B1.1 designate it: M22x1-6H-LH, 1/4-20 UNC-2B-LH), thread_depth? (from the face the hole starts on, past any counterbore or countersink), extent (this hole's): {type: through} | {type: blind, depth (from the face the hole starts on)}, form: {type: simple} | {type: drilled, tip_angle} | {type: counterbore, diameter, depth} | {type: countersink, diameter, angle}, start, start_face, direction (in the model as it is now, after a solid.move of the body, in the hole's own component)} in mm and radians; lines?, text? (the lines joined by newlines). Works with a drawing open or with none. Holes of other features are not supported yet
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "inspect",
  "id": "drawing.hole_callout",
  "label": "Hole Callout",
  "panel": "",
  "params": "feature: the Hole feature's id; point?: its sketch point id (one of the holes it drills at sketch points; none for a hole placed by position); units?: a length unit (mm, in, yd, …; default the open drawing's fixed unit, else the design's); decimals?: 0…6 (default 2; inches show at least 3); language?: the content language, a BCP 47 tag (default the open drawing's, else en), which a through hole's word follows; numbers take the open drawing's decimal mark (its profile's, as its dimensions'), else a point; count?: before (default, `2× ⌀6 THRU`) or after (`⌀6 THRU (x2)`), where the count of holes alike goes → hole: {feature, point?}; status: resolved | suppressed (the feature is) | failed (it did not evaluate; a later feature removed the hole, moved it some way other than solid.move, or changed its diameter or depth; or it is in sheet metal, not supported yet) | lost (the feature or the point is gone; never moved to another hole); reason? (failed, lost); callout? {count (holes the feature drills and the copies of them, made by later patterns and mirrors, that read alike), unlike? (copies that read otherwise, not counted), diameter (the drilled one), thread? (its standard designation: M8x1, a coarse one without its pitch, M8), thread_class? (the feature's, such as 6H or 2B), hand? (right | left, with thread; the text writes the thread as ISO 965-1 and ASME B1.1 designate it: M22x1-6H-LH, 1/4-20 UNC-2B-LH), thread_depth? (from the face the hole starts on, past any counterbore or countersink), extent (this hole's): {type: through} | {type: blind, depth (from the face the hole starts on)}, form: {type: simple} | {type: drilled, tip_angle} | {type: counterbore, diameter, depth} | {type: countersink, diameter, angle}, start, start_face, direction (in the model as it is now, after a solid.move of the body, in the hole's own component)} in mm and radians; lines?, text? (the lines joined by newlines). Works with a drawing open or with none. Holes of other features are not supported yet",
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | metadata changed | output: modified |
| 0.53.0 | metadata changed | input: modified |
| 0.52.0 | metadata changed | input: introduced, output: introduced |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | unchanged | unchanged |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
