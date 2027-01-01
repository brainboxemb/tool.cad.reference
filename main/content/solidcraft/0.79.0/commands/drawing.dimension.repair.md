{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension.repair",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.dimension.repair.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.dimension.repair.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.dimension.repair.json)

## Input JSON Schema

What \`drawing.dimension.repair\` takes: the dimension, which of its references, and what that reference names now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimension ` | [` DrawingDimensionId `](#input-json-schema-type-drawingdimensionid) | Yes |  |  |
| ` pick ` | [` DrawingReferencePick `](#input-json-schema-type-drawingreferencepick) | Yes |  |  |
| ` slot ` | [` DrawingDimensionSlot `](#input-json-schema-type-drawingdimensionslot) | Yes |  |  |


### Referenced types

#### Input JSON Schema type DrawingDimensionId

` string `

A dimension's id: 13 characters of lowercase Crockford base32. pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingDimensionSlot

` string ` \| ` integer `

Which of a dimension's references: \`a\` or \`b\` (a linear dimension's corners, an angle's lines, or the faces of silhouettes or of faces), \`edge\` (a length's or a radial dimension's), \`face\` (a cylinder's or a sphere's), \`origin\` (a set's), \`circle\` (a pitch circle's dimension's), or a chain's point or a set's target by its number from 0.

- ` anyOf 1 ` — ` string `: enum: ` ["a", "b", "edge", "face", "origin", "circle"] `
- ` anyOf 2 ` — ` integer `: minimum: ` 0 `; maximum: ` 63 `

#### Input JSON Schema type DrawingReferencePick

` object `

What a reference names now: \{edge: an edge\}, \{corner: a corner\} or \{face: a face\}, each as drawing.dimension.add takes it but without path (the reference keeps its own); a candidate inspect lists is one as it stands. A centre annotation is named again by \{centre: \{mark\}, \{line\_end: \{line, end\}\}, \{line\}, \{circle\} or \{radius: \{circle, hole\}\}\}, each by its id.


### Exact Input JSON Schema

```json
{
  "$defs": {
    "DrawingDimensionId": {
      "description": "A dimension's id: 13 characters of lowercase Crockford base32.",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingDimensionSlot": {
      "anyOf": [
        {
          "enum": [
            "a",
            "b",
            "edge",
            "face",
            "origin",
            "circle"
          ],
          "type": "string"
        },
        {
          "maximum": 63,
          "minimum": 0,
          "type": "integer"
        }
      ],
      "description": "Which of a dimension's references: `a` or `b` (a linear dimension's corners, an angle's lines, or the faces of silhouettes or of faces), `edge` (a length's or a radial dimension's), `face` (a cylinder's or a sphere's), `origin` (a set's), `circle` (a pitch circle's dimension's), or a chain's point or a set's target by its number from 0."
    },
    "DrawingReferencePick": {
      "description": "What a reference names now: {edge: an edge}, {corner: a corner} or {face: a face}, each as drawing.dimension.add takes it but without path (the reference keeps its own); a candidate inspect lists is one as it stands. A centre annotation is named again by {centre: {mark}, {line_end: {line, end}}, {line}, {circle} or {radius: {circle, hole}}}, each by its id.",
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.dimension.repair` takes: the dimension, which of its references, and what that\nreference names now.",
  "properties": {
    "dimension": {
      "$ref": "#/$defs/DrawingDimensionId"
    },
    "pick": {
      "$ref": "#/$defs/DrawingReferencePick"
    },
    "slot": {
      "$ref": "#/$defs/DrawingDimensionSlot"
    }
  },
  "required": [
    "dimension",
    "slot",
    "pick"
  ],
  "title": "RepairParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A dimension as the model has it now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` dimension ` | ` string ` | Yes |  |  |
| ` exact ` | ` boolean ` | Yes | Every name it measures was found by exact history. |  |
| ` first_end ` | [` EndStyle `](#output-json-schema-type-endstyle) | Yes | How its dimension lines end at the first thing it measures from: its own end style there, else its sheet's. |  |
| ` record ` | ` not specified ` | Yes | The record, as the drawing saves it. |  |
| ` second_end ` | [` EndStyle `](#output-json-schema-type-endstyle) | Yes | How its dimension lines end at the other end: its own end style there, else its sheet's. |  |
| ` status ` | ` string ` | Yes | \`ok\`, \`overridden\`, \`ambiguous\`, \`suppressed\`, \`failed\`, \`lost\` or \`unmeasurable\`. |  |
| ` view ` | ` string ` | Yes |  |  |
| ` candidates ` | ` array ` of ([` CandidateResult `](#output-json-schema-type-candidateresult)) | No | What its name finds when ambiguous, or the leads when lost: never taken but by a repair. |  |
| ` dry_run ` | ` boolean ` | No | \`true\` for a dry run of \`drawing.dimension.add\`, which added nothing; left out otherwise. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` followed ` | [` FollowedResult `](#output-json-schema-type-followedresult) \| ` null ` | No | The tolerance and role of the sketch dimension it was brought in from (\`record.tolerance\_from\`), when that one has any and this still reads its value: shown unless the record has its own. |  |
| ` foreshortened ` | ` boolean \| null ` | No | Whether a measured line leaves the view's plane, so the view shows it shorter. |  |
| ` last_good ` | ` number \| null ` | No | When it has no value now: the last one it read, kept when the design is saved, as \`value\` gives it. | format: ` "double" ` |
| ` layout ` | [` DimensionLayoutResult `](#output-json-schema-type-dimensionlayoutresult) \| ` null ` | No | Where it sits on its view's sheet now, the model read as it is now; none when it isn't drawn. |  |
| ` layout_why ` | ` string \| null ` | No | Why it has no layout, or no box for its text, when \`status\` doesn't already say it. |  |
| ` measured_text ` | ` string \| null ` | No | Its measured number as it reads with no text of its own, whenever it is measured: what a dimension whose text hides it would show again. |  |
| ` members ` | ` array ` of ([` MemberResult `](#output-json-schema-type-memberresult)) | No | A chain's members, from its first point to its last, or a set's, one for each target in its order. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` text ` | ` string \| null ` | No | What it shows: its text with \`\{value\}\` filled in, else the number in the drawing's units; none for a chain or a set, which show their members'. |  |
| ` value ` | ` number \| null ` | No | What it reads: model millimetres, or degrees for an angle; a chain's overall, how far a set's farthest target is. | format: ` "double" ` |
| ` warnings ` | ` array ` of (` string `) | No | What to know about it: a view edited since to leave out what it points at. |  |
| ` why ` | ` string \| null ` | No | Why it failed, is lost or is unmeasurable. |  |


### Structure: ` candidates `

- ` Array item ` — [` CandidateResult `](#output-json-schema-type-candidateresult)

### Structure: ` followed `

- ` anyOf 1 ` — [` FollowedResult `](#output-json-schema-type-followedresult)
- ` anyOf 2 ` — ` null `

### Structure: ` layout `

- ` anyOf 1 ` — [` DimensionLayoutResult `](#output-json-schema-type-dimensionlayoutresult)
- ` anyOf 2 ` — ` null `

### Structure: ` members `

- ` Array item ` — [` MemberResult `](#output-json-schema-type-memberresult)

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` warnings `

- ` Array item ` — ` string `

### Referenced types

#### Output JSON Schema type ArrowResult

` object `

An arrowhead of a dimension on its sheet.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` points ` | ` array ` of (` number `) | Yes | The unit direction it points in. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` tip ` | ` array ` of (` number `) | Yes | Its tip: paper millimetres from the sheet's lower-left corner. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` end ` | [` LineEnd `](#output-json-schema-type-lineend) \| ` null ` | No | The end of its dimension line it is at, whose style is the dimension's \`first\_end\` or \`second\_end\`; none for a note's. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type CandidateResult

` object ` \| ` object ` \| ` object `

One of the things an ambiguous reference's name finds, or a lead a lost one lists: as it stands, a repair's pick.

- ` oneOf 1 ` — ` object `: An edge, as \`\{body, index\}\` names it.
    - ` edge ` — ` object ` (required in this object)
        - ` body ` — ` string ` (required in this object)
        - ` index ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 2 ` — ` object `: A point where the named edges meet, in the design's frame.
    - ` corner ` — ` array ` of (` number `) (required in this object): minItems: ` 3 `; maxItems: ` 3 `
        - ` Array item ` — ` number `: format: ` "double" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.
- ` oneOf 3 ` — ` object `: A face, as \`\{body, index\}\` names it.
    - ` face ` — ` object ` (required in this object)
        - ` body ` — ` string ` (required in this object)
        - ` index ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `
    - ` finished_sketch ` — ` string `: Name of the sketch finished before this edit started.

#### Output JSON Schema type DimensionLayoutResult

` object `

Where a dimension's parts sit on its view's sheet, in paper millimetres from the sheet's lower-left corner (the frame of \`drawing.scene\`): its lines as laid out, before an arrowhead stops one at its base. The ink, a descender included, is in \`drawing.scene\`'s \`objects\[\].bounds\_mm\`.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` arrows ` | ` array ` of ([` ArrowResult `](#output-json-schema-type-arrowresult)) | Yes |  |  |
| ` dimension_lines ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Lines and arcs from arrow tip to arrow tip, with any run-on to a text outside. |  |
| ` extension_lines ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Each from near what it measures to past the dimension line; a chain's shared one once. |  |
| ` text_boxes ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Each set text's box, as the arrows fit by (its cap height and measured width): start and end on the line's side, then end and start on the far side, so it reads from its first corner to its second. A chain has one for each member, from its first point. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type EndStyle

` string `

How dimension lines and leaders end: a filled, closed or open arrowhead, an oblique stroke, a dot, an open circle or none. enum: ` ["filled_arrow", "closed_arrow", "open_arrow", "oblique", "dot", "open_circle", "none"] `


#### Output JSON Schema type FollowedResult

` object `

What the sketch dimension a dimension follows says beside its value.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` role ` | [` RoleParam `](#output-json-schema-type-roleparam) | Yes | \`normal\`, \`auxiliary\` or \`exact\`. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` tolerance ` | ` not specified ` | No | The tolerance beside the value this reads: deviations and limits in mm, or radians for an angle. |  |


#### Output JSON Schema type LineEnd

` string `

Which end of a dimension line an arrow is at, by what the dimension measures and not by where it is drawn: the first is at the first thing it names (a baseline set's origin, the link's earlier point in a chain), and on a radius or a diameter at the rim nearest its text. enum: ` ["first", "second"] `


#### Output JSON Schema type MemberResult

` object `

One of a chain's or a set's members as the model has it now.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` text ` | ` string ` | Yes |  |  |
| ` value ` | ` number ` | Yes | Model millimetres: an ordinate set's negative for a target before its origin. | format: ` "double" ` |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |


#### Output JSON Schema type RoleParam

` string `

A dimension's role. enum: ` ["normal", "auxiliary", "exact"] `


### Exact Output JSON Schema

```json
{
  "$defs": {
    "ArrowResult": {
      "description": "An arrowhead of a dimension on its sheet.",
      "properties": {
        "end": {
          "anyOf": [
            {
              "$ref": "#/$defs/LineEnd"
            },
            {
              "type": "null"
            }
          ],
          "description": "The end of its dimension line it is at, whose style is the dimension's `first_end` or\n`second_end`; none for a note's."
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "points": {
          "description": "The unit direction it points in.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "tip": {
          "description": "Its tip: paper millimetres from the sheet's lower-left corner.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "tip",
        "points"
      ],
      "type": "object"
    },
    "CandidateResult": {
      "description": "One of the things an ambiguous reference's name finds, or a lead a lost one lists: as it stands,\na repair's pick.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "An edge, as `{body, index}` names it.",
          "properties": {
            "edge": {
              "properties": {
                "body": {
                  "type": "string"
                },
                "index": {
                  "format": "uint",
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "body",
                "index"
              ],
              "type": "object"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A point where the named edges meet, in the design's frame.",
          "properties": {
            "corner": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "corner"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A face, as `{body, index}` names it.",
          "properties": {
            "face": {
              "properties": {
                "body": {
                  "type": "string"
                },
                "index": {
                  "format": "uint",
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "body",
                "index"
              ],
              "type": "object"
            },
            "finished_sketch": {
              "description": "Name of the sketch finished before this edit started.",
              "type": "string"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        }
      ]
    },
    "DimensionLayoutResult": {
      "description": "Where a dimension's parts sit on its view's sheet, in paper millimetres from the sheet's lower-left\ncorner (the frame of `drawing.scene`): its lines as laid out, before an arrowhead stops one at its\nbase. The ink, a descender included, is in `drawing.scene`'s `objects[].bounds_mm`.",
      "properties": {
        "arrows": {
          "items": {
            "$ref": "#/$defs/ArrowResult"
          },
          "type": "array"
        },
        "dimension_lines": {
          "description": "Lines and arcs from arrow tip to arrow tip, with any run-on to a text outside.",
          "items": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "type": "array"
          },
          "type": "array"
        },
        "extension_lines": {
          "description": "Each from near what it measures to past the dimension line; a chain's shared one once.",
          "items": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "type": "array"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "text_boxes": {
          "description": "Each set text's box, as the arrows fit by (its cap height and measured width): start and end on\nthe line's side, then end and start on the far side, so it reads from its first corner to its\nsecond. A chain has one for each member, from its first point.",
          "items": {
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 2,
              "minItems": 2,
              "type": "array"
            },
            "maxItems": 4,
            "minItems": 4,
            "type": "array"
          },
          "type": "array"
        }
      },
      "required": [
        "extension_lines",
        "dimension_lines",
        "arrows",
        "text_boxes"
      ],
      "type": "object"
    },
    "EndStyle": {
      "description": "How dimension lines and leaders end: a filled, closed or open arrowhead, an oblique stroke, a dot, an open circle or none.",
      "enum": [
        "filled_arrow",
        "closed_arrow",
        "open_arrow",
        "oblique",
        "dot",
        "open_circle",
        "none"
      ],
      "type": "string"
    },
    "FollowedResult": {
      "description": "What the sketch dimension a dimension follows says beside its value.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "role": {
          "$ref": "#/$defs/RoleParam",
          "description": "`normal`, `auxiliary` or `exact`."
        },
        "tolerance": {
          "description": "The tolerance beside the value this reads: deviations and limits in mm, or radians for an angle."
        }
      },
      "required": [
        "role"
      ],
      "type": "object"
    },
    "LineEnd": {
      "description": "Which end of a dimension line an arrow is at, by what the dimension measures and not by where it\nis drawn: the first is at the first thing it names (a baseline set's origin, the link's earlier\npoint in a chain), and on a radius or a diameter at the rim nearest its text.",
      "enum": [
        "first",
        "second"
      ],
      "type": "string"
    },
    "MemberResult": {
      "description": "One of a chain's or a set's members as the model has it now.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "text": {
          "type": "string"
        },
        "value": {
          "description": "Model millimetres: an ordinate set's negative for a target before its origin.",
          "format": "double",
          "type": "number"
        }
      },
      "required": [
        "value",
        "text"
      ],
      "type": "object"
    },
    "RoleParam": {
      "description": "A dimension's role.",
      "enum": [
        "normal",
        "auxiliary",
        "exact"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A dimension as the model has it now.",
  "properties": {
    "candidates": {
      "description": "What its name finds when ambiguous, or the leads when lost: never taken but by a repair.",
      "items": {
        "$ref": "#/$defs/CandidateResult"
      },
      "type": "array"
    },
    "dimension": {
      "type": "string"
    },
    "dry_run": {
      "description": "`true` for a dry run of `drawing.dimension.add`, which added nothing; left out otherwise.",
      "type": "boolean"
    },
    "exact": {
      "description": "Every name it measures was found by exact history.",
      "type": "boolean"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "first_end": {
      "$ref": "#/$defs/EndStyle",
      "description": "How its dimension lines end at the first thing it measures from: its own end style there,\nelse its sheet's."
    },
    "followed": {
      "anyOf": [
        {
          "$ref": "#/$defs/FollowedResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "The tolerance and role of the sketch dimension it was brought in from (`record.tolerance_from`),\nwhen that one has any and this still reads its value: shown unless the record has its own."
    },
    "foreshortened": {
      "description": "Whether a measured line leaves the view's plane, so the view shows it shorter.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "last_good": {
      "description": "When it has no value now: the last one it read, kept when the design is saved, as `value` gives it.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "layout": {
      "anyOf": [
        {
          "$ref": "#/$defs/DimensionLayoutResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where it sits on its view's sheet now, the model read as it is now; none when it isn't drawn."
    },
    "layout_why": {
      "description": "Why it has no layout, or no box for its text, when `status` doesn't already say it.",
      "type": [
        "string",
        "null"
      ]
    },
    "measured_text": {
      "description": "Its measured number as it reads with no text of its own, whenever it is measured: what a\ndimension whose text hides it would show again.",
      "type": [
        "string",
        "null"
      ]
    },
    "members": {
      "description": "A chain's members, from its first point to its last, or a set's, one for each target in its order.",
      "items": {
        "$ref": "#/$defs/MemberResult"
      },
      "type": "array"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "record": {
      "description": "The record, as the drawing saves it."
    },
    "second_end": {
      "$ref": "#/$defs/EndStyle",
      "description": "How its dimension lines end at the other end: its own end style there, else its sheet's."
    },
    "status": {
      "description": "`ok`, `overridden`, `ambiguous`, `suppressed`, `failed`, `lost` or `unmeasurable`.",
      "type": "string"
    },
    "text": {
      "description": "What it shows: its text with `{value}` filled in, else the number in the drawing's units;\nnone for a chain or a set, which show their members'.",
      "type": [
        "string",
        "null"
      ]
    },
    "value": {
      "description": "What it reads: model millimetres, or degrees for an angle; a chain's overall, how far a set's farthest target is.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "view": {
      "type": "string"
    },
    "warnings": {
      "description": "What to know about it: a view edited since to leave out what it points at.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "why": {
      "description": "Why it failed, is lost or is unmeasurable.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "dimension",
    "view",
    "record",
    "first_end",
    "second_end",
    "status",
    "exact"
  ],
  "title": "DimensionResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
dimension: its id, one that reads lost or ambiguous; slot: which of its references, a or b (a linear dimension's corners, an angle's lines, the faces of silhouettes or of faces), edge (a length's or a radial one's), face (a cylinder's, a sphere's or a cone's), origin (a set's), a chain's point or a set's target by its number from 0, circle (a pitch one's), or a or b (a dimension between centres' ends, an angle's lines between centre lines), one that no longer finds the one thing it names; pick: what that reference names now, {edge}, {corner} or {face} (an angle's axis takes a face of its cylinder or cone, its edge an edge), each as add takes it but without path (it keeps its own), or for a deleted centre annotation another of the same view by its id, {centre: {mark}, {line_end: {line, end: a or b}}, {line}, {circle} or {radius: {circle, hole}}}, as add names them; a candidate inspect lists of the slot's kind passes back as it stands → what drawing.dimension.inspect answers for it. Saved by name; its id, view, place and settings stay, and one the view can't measure is refused. Unless the pick is what the sketch dimension it was brought in from measures, it no longer shows that one's tolerance (a warning says so). One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "dimension",
  "id": "drawing.dimension.repair",
  "label": "Repair Drawing Dimension",
  "panel": "",
  "params": "dimension: its id, one that reads lost or ambiguous; slot: which of its references, a or b (a linear dimension's corners, an angle's lines, the faces of silhouettes or of faces), edge (a length's or a radial one's), face (a cylinder's, a sphere's or a cone's), origin (a set's), a chain's point or a set's target by its number from 0, circle (a pitch one's), or a or b (a dimension between centres' ends, an angle's lines between centre lines), one that no longer finds the one thing it names; pick: what that reference names now, {edge}, {corner} or {face} (an angle's axis takes a face of its cylinder or cone, its edge an edge), each as add takes it but without path (it keeps its own), or for a deleted centre annotation another of the same view by its id, {centre: {mark}, {line_end: {line, end: a or b}}, {line}, {circle} or {radius: {circle, hole}}}, as add names them; a candidate inspect lists of the slot's kind passes back as it stands → what drawing.dimension.inspect answers for it. Saved by name; its id, view, place and settings stay, and one the view can't measure is refused. Unless the pick is what the sketch dimension it was brought in from measures, it no longer shows that one's tolerance (a warning says so). One undo step; no model is evaluated.",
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
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | output: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | metadata changed | input: modified, output: modified |
| 0.48.1 | unchanged | output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
