{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.note.add",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.note.add.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.note.add.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.note.add.json)

## Input JSON Schema

What \`drawing.note.add\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchor ` | [` AnchorParam `](#input-json-schema-type-anchorparam) | Yes |  |  |
| ` at ` | ` array ` of (` number `) | Yes | Where it sits on paper, in millimetres from its sheet's lower-left corner, or from its view's centre. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` content ` | [` NoteContent `](#input-json-schema-type-notecontent) | Yes |  |  |
| ` align ` | ` string ` | No | Which end of its text sits at its place: \`left\` (the default: the note starts where it is placed), \`centre\` or \`right\`. Each line of a note with several stands the same way: starting at the place for \`left\`, centred on it for \`centre\`, ending at it for \`right\`. | enum: ` ["left", "centre", "center", "right"] ` |
| ` at_edge ` | [` AtEdge `](#input-json-schema-type-atedge) | No | Where an edge anchor's leader ends on the edge: \`middle\` (the default) or \`picked\`, the edge's \`point\`. Branches end on their edges' middles. |  |
| ` branches ` | ` array ` of ([` BranchParam `](#input-json-schema-type-branchparam)) | No | More leaders, for a note on a view: 16 leaders in all, its anchor's included. |  |
| ` cap_mm ` | ` number ` | No | The height of its capitals on paper, in millimetres: 0.5 to 100. | format: ` "double" ` |
| ` rotation ` | ` number ` | No | How far its text is turned about its place, in degrees anticlockwise, kept as 0 up to 360, to 0.01. None: level. | format: ` "double" ` |
| ` wrap_mm ` | ` number ` | No | The width its lines wrap to on paper, in millimetres: 1 to 5000. A line longer than that breaks between words; a word wider stands on a line of its own. None: each line is as long as its text. | format: ` "double" ` |


### Structure: ` at `

- ` Array item ` — ` number `: format: ` "double" `

### Structure: ` branches `

- ` Array item ` — [` BranchParam `](#input-json-schema-type-branchparam)

### Referenced types

#### Input JSON Schema type AnchorParam

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

What a note belongs to.

- ` oneOf 1 ` — ` object `: A sheet, by id or name.
    - ` sheet ` — ` string ` (required in this object)
- ` oneOf 2 ` — ` object `: A view id or unambiguous label in the open drawing; ids take priority.
    - ` view ` — [` DrawingViewId `](#input-json-schema-type-drawingviewid) (required in this object)
- ` oneOf 3 ` — ` object `: An edge of the view's model: its leader ends on the edge's middle.
    - ` edge ` — ` object ` (required in this object)
        - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
        - ` view ` — [` DrawingViewId `](#input-json-schema-type-drawingviewid) (required in this object): A view id or unambiguous label in the open drawing; ids take priority.
- ` oneOf 4 ` — ` object `: A corner or a centre of the view's model: its leader ends there.
    - ` corner ` — ` object ` (required in this object)
        - ` corner ` — [` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner) (required in this object)
        - ` view ` — [` DrawingViewId `](#input-json-schema-type-drawingviewid) (required in this object): A view id or unambiguous label in the open drawing; ids take priority.
- ` oneOf 5 ` — ` object `: A centre annotation of the view, by its id: \{mark\}, \{line\}, \{line\_end: \{line, end: a or b\}\} or \{circle\}. Its leader ends on the mark's or the circle's centre, the line's own end, or the line's middle.
    - ` centre ` — ` object ` (required in this object)
        - ` centre ` — [` CentrePickParam `](#input-json-schema-type-centrepickparam) (required in this object)
        - ` view ` — [` DrawingViewId `](#input-json-schema-type-drawingviewid) (required in this object)

#### Input JSON Schema type AtEdge

` "middle" ` \| ` "picked" `

Where on its edge a balloon's arrow or a note's leader ends (#22195).

- ` oneOf 1 ` — ` "middle" `: The edge's middle.
- ` oneOf 2 ` — ` "picked" `: Where the edge was picked: its \`point\`, kept as a part of the edge's length from its start, so it follows the edge as the model changes.

#### Input JSON Schema type BranchParam

` object ` \| ` object ` \| ` object `

Another leader of a note on a view, picked as its anchor's edge, corner or centre annotation is.

- ` oneOf 1 ` — ` object `: Its leader ends on the edge's middle.
    - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
- ` oneOf 2 ` — ` object `: Its leader ends on the corner or the centre.
    - ` corner ` — [` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner) (required in this object)
- ` oneOf 3 ` — ` object `: Its leader ends on a centre annotation of the note's view, as an anchor's does.
    - ` centre ` — [` CentrePickParam `](#input-json-schema-type-centrepickparam) (required in this object)

#### Input JSON Schema type CentrePickParam

` object ` \| ` object ` \| ` object ` \| ` object ` \| ` object `

A centre annotation a repair names now, by its id, as \`drawing.dimension.add\` names one: a centre mark, one of a centre line's ends or the line, a pitch circle, or a pitch circle's radius through one of its holes (its number from 0). A note's leader names one the same way.

- ` oneOf 1 ` — ` object `
    - ` mark ` — [` DrawingCentreMarkId `](#input-json-schema-type-drawingcentremarkid) (required in this object)
- ` oneOf 2 ` — ` object `
    - ` line_end ` — ` object ` (required in this object)
        - ` end ` — ` string ` (required in this object)
        - ` line ` — [` DrawingCentreLineId `](#input-json-schema-type-drawingcentrelineid) (required in this object)
- ` oneOf 3 ` — ` object `
    - ` line ` — [` DrawingCentreLineId `](#input-json-schema-type-drawingcentrelineid) (required in this object)
- ` oneOf 4 ` — ` object `
    - ` circle ` — [` DrawingCentreCircleId `](#input-json-schema-type-drawingcentrecircleid) (required in this object)
- ` oneOf 5 ` — ` object `
    - ` radius ` — ` object ` (required in this object)
        - ` circle ` — [` DrawingCentreCircleId `](#input-json-schema-type-drawingcentrecircleid) (required in this object)
        - ` hole ` — ` integer ` (required in this object): minimum: ` 0 `; format: ` "uint" `

#### Input JSON Schema type DrawingCentreCircleId

` string `

Centre circle id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingCentreLineId

` string `

Centre line id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingCentreMarkId

` string `

Centre mark id, in lowercase Crockford base32; pattern: ` "^[0-9a-hjkmnp-tv-z]{13}$" `


#### Input JSON Schema type DrawingDimensionCorner

` array ` of (` number `) \| ` object `

A corner: a point \[x, y, z\] in the design's frame, or \{point\} (on a dimension measured horizontally, vertically or along a direction, a point where no corner is can be the outermost point of a circle, an arc or another curved edge that way, or the other way, saved as that edge), \{edges: \[2 to 16 edges that meet there, or one edge: its end that no other edge reaches, as a dome's tip on its axis\]\}, \{centre: an edge that is a circle or an arc\} for its centre (a hole's), \{midpoint: a straight edge\} for its middle, \{extreme: an edge that is a circle, an arc or another curve, side: "low" or "high"\} for its point least far or farthest along a dimension's direction (horizontally, vertically or along a direction; only drawing.dimension.add and a set's new targets, and not on a section view), or \{intersection: \{a, b\}\} for the virtual sharp where two lines meet (each line \{edge: an edge\} or \{axis: a cylinder or cone face\}, with its own path?), with path? as an edge's.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingDimensionEdge

` array ` of (` number `) \| ` object `

An edge: a point on it \[x, y, z\] in the design's frame, or \{point\} or \{body, index\} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top.

- ` anyOf 1 ` — ` array ` of (` number `): minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `
- ` anyOf 2 ` — ` object `

#### Input JSON Schema type DrawingViewId

` string `

An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.


#### Input JSON Schema type NoteContent

` string ` \| ` array<not specified> `

What a note says: plain text, or a list of \{text\} and \{field: \{source: component\|drawing\|sheet\|revision, key, format?\}\}.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array<not specified> `

### Exact Input JSON Schema

```json
{
  "$defs": {
    "AnchorParam": {
      "description": "What a note belongs to.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "A sheet, by id or name.",
          "properties": {
            "sheet": {
              "type": "string"
            }
          },
          "required": [
            "sheet"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A view id or unambiguous label in the open drawing; ids take priority.",
          "properties": {
            "view": {
              "$ref": "#/$defs/DrawingViewId"
            }
          },
          "required": [
            "view"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "An edge of the view's model: its leader ends on the edge's middle.",
          "properties": {
            "edge": {
              "additionalProperties": false,
              "properties": {
                "edge": {
                  "$ref": "#/$defs/DrawingDimensionEdge"
                },
                "view": {
                  "$ref": "#/$defs/DrawingViewId",
                  "description": "A view id or unambiguous label in the open drawing; ids take priority."
                }
              },
              "required": [
                "view",
                "edge"
              ],
              "type": "object"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A corner or a centre of the view's model: its leader ends there.",
          "properties": {
            "corner": {
              "additionalProperties": false,
              "properties": {
                "corner": {
                  "$ref": "#/$defs/DrawingDimensionCorner"
                },
                "view": {
                  "$ref": "#/$defs/DrawingViewId",
                  "description": "A view id or unambiguous label in the open drawing; ids take priority."
                }
              },
              "required": [
                "view",
                "corner"
              ],
              "type": "object"
            }
          },
          "required": [
            "corner"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "A centre annotation of the view, by its id: {mark}, {line}, {line_end: {line, end: a or b}}\nor {circle}. Its leader ends on the mark's or the circle's centre, the line's own end, or the\nline's middle.",
          "properties": {
            "centre": {
              "additionalProperties": false,
              "properties": {
                "centre": {
                  "$ref": "#/$defs/CentrePickParam"
                },
                "view": {
                  "$ref": "#/$defs/DrawingViewId"
                }
              },
              "required": [
                "view",
                "centre"
              ],
              "type": "object"
            }
          },
          "required": [
            "centre"
          ],
          "type": "object"
        }
      ]
    },
    "AtEdge": {
      "description": "Where on its edge a balloon's arrow or a note's leader ends (#22195).",
      "oneOf": [
        {
          "const": "middle",
          "description": "The edge's middle.",
          "type": "string"
        },
        {
          "const": "picked",
          "description": "Where the edge was picked: its `point`, kept as a part of the edge's length from its start,\nso it follows the edge as the model changes.",
          "type": "string"
        }
      ]
    },
    "BranchParam": {
      "description": "Another leader of a note on a view, picked as its anchor's edge, corner or centre annotation is.",
      "oneOf": [
        {
          "additionalProperties": false,
          "description": "Its leader ends on the edge's middle.",
          "properties": {
            "edge": {
              "$ref": "#/$defs/DrawingDimensionEdge"
            }
          },
          "required": [
            "edge"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Its leader ends on the corner or the centre.",
          "properties": {
            "corner": {
              "$ref": "#/$defs/DrawingDimensionCorner"
            }
          },
          "required": [
            "corner"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "description": "Its leader ends on a centre annotation of the note's view, as an anchor's does.",
          "properties": {
            "centre": {
              "$ref": "#/$defs/CentrePickParam"
            }
          },
          "required": [
            "centre"
          ],
          "type": "object"
        }
      ]
    },
    "CentrePickParam": {
      "description": "A centre annotation a repair names now, by its id, as `drawing.dimension.add` names one: a\ncentre mark, one of a centre line's ends or the line, a pitch circle, or a pitch circle's radius\nthrough one of its holes (its number from 0). A note's leader names one the same way.",
      "oneOf": [
        {
          "additionalProperties": false,
          "properties": {
            "mark": {
              "$ref": "#/$defs/DrawingCentreMarkId"
            }
          },
          "required": [
            "mark"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "line_end": {
              "additionalProperties": false,
              "properties": {
                "end": {
                  "type": "string"
                },
                "line": {
                  "$ref": "#/$defs/DrawingCentreLineId"
                }
              },
              "required": [
                "line",
                "end"
              ],
              "type": "object"
            }
          },
          "required": [
            "line_end"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "line": {
              "$ref": "#/$defs/DrawingCentreLineId"
            }
          },
          "required": [
            "line"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "circle": {
              "$ref": "#/$defs/DrawingCentreCircleId"
            }
          },
          "required": [
            "circle"
          ],
          "type": "object"
        },
        {
          "additionalProperties": false,
          "properties": {
            "radius": {
              "additionalProperties": false,
              "properties": {
                "circle": {
                  "$ref": "#/$defs/DrawingCentreCircleId"
                },
                "hole": {
                  "format": "uint",
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "circle",
                "hole"
              ],
              "type": "object"
            }
          },
          "required": [
            "radius"
          ],
          "type": "object"
        }
      ]
    },
    "DrawingCentreCircleId": {
      "description": "Centre circle id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingCentreLineId": {
      "description": "Centre line id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingCentreMarkId": {
      "description": "Centre mark id, in lowercase Crockford base32",
      "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
      "type": "string"
    },
    "DrawingDimensionCorner": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "object"
        }
      ],
      "description": "A corner: a point [x, y, z] in the design's frame, or {point} (on a dimension measured horizontally, vertically or along a direction, a point where no corner is can be the outermost point of a circle, an arc or another curved edge that way, or the other way, saved as that edge), {edges: [2 to 16 edges that meet there, or one edge: its end that no other edge reaches, as a dome's tip on its axis]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), {midpoint: a straight edge} for its middle, {extreme: an edge that is a circle, an arc or another curve, side: \"low\" or \"high\"} for its point least far or farthest along a dimension's direction (horizontally, vertically or along a direction; only drawing.dimension.add and a set's new targets, and not on a section view), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
    },
    "DrawingDimensionEdge": {
      "anyOf": [
        {
          "items": {
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "type": "object"
        }
      ],
      "description": "An edge: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top."
    },
    "DrawingViewId": {
      "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
      "type": "string"
    },
    "NoteContent": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "type": "array"
        }
      ],
      "description": "What a note says: plain text, or a list of {text} and {field: {source: component|drawing|sheet|revision, key, format?}}."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.note.add` takes.",
  "properties": {
    "align": {
      "description": "Which end of its text sits at its place: `left` (the default: the note starts where it is placed), `centre` or `right`.\nEach line of a note with several stands the same way: starting at the place for `left`, centred on it for `centre`, ending at it for `right`.",
      "enum": [
        "left",
        "centre",
        "center",
        "right"
      ],
      "type": "string"
    },
    "anchor": {
      "$ref": "#/$defs/AnchorParam"
    },
    "at": {
      "description": "Where it sits on paper, in millimetres from its sheet's lower-left corner, or from its view's centre.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "at_edge": {
      "$ref": "#/$defs/AtEdge",
      "description": "Where an edge anchor's leader ends on the edge: `middle` (the default) or `picked`, the\nedge's `point`. Branches end on their edges' middles."
    },
    "branches": {
      "description": "More leaders, for a note on a view: 16 leaders in all, its anchor's included.",
      "items": {
        "$ref": "#/$defs/BranchParam"
      },
      "type": "array"
    },
    "cap_mm": {
      "description": "The height of its capitals on paper, in millimetres: 0.5 to 100.",
      "format": "double",
      "type": "number"
    },
    "content": {
      "$ref": "#/$defs/NoteContent"
    },
    "rotation": {
      "description": "How far its text is turned about its place, in degrees anticlockwise, kept as 0 up to 360, to 0.01. None: level.",
      "format": "double",
      "type": "number"
    },
    "wrap_mm": {
      "description": "The width its lines wrap to on paper, in millimetres: 1 to 5000. A line longer than that breaks\nbetween words; a word wider stands on a line of its own. None: each line is as long as its text.",
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "anchor",
    "at",
    "content"
  ],
  "title": "AddParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A note as the model has it now.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` exact ` | ` boolean ` | Yes | What it points at was found by exact history. |  |
| ` note ` | ` string ` | Yes |  |  |
| ` record ` | ` not specified ` | Yes | The record, as the drawing saves it. It has no \`align\` for a note saved before alignments. |  |
| ` status ` | ` string ` | Yes | \`ok\`, \`ambiguous\`, \`suppressed\` or \`lost\`. A note that points at nothing is always \`ok\`. |  |
| ` text ` | ` string ` | Yes | What it says now, each field read for its sheet: a field with no value says nothing. |  |
| ` align ` | ` string ` | No | Which end of its text sits at its place; absent for a note saved before alignments, whose block is centred on it with its lines starting at the block's left edge. | enum: ` ["left", "centre", "center", "right"] ` |
| ` branches ` | ` array ` of ([` BranchResult `](#output-json-schema-type-branchresult)) | No | Each branch, in order, as the model has it now: one lost loses only its own leader. |  |
| ` candidates ` | ` array ` of ([` CandidateResult `](#output-json-schema-type-candidateresult)) | No |  |  |
| ` fields ` | ` array ` of ([` FieldResult `](#output-json-schema-type-fieldresult)) | No | Each field it reads, in order, as its sheet reads it now. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` layout ` | [` NoteLayoutResult `](#output-json-schema-type-notelayoutresult) \| ` null ` | No | Where it sits on its sheet now, the model read as it is now; none when it isn't drawn. |  |
| ` layout_why ` | ` string \| null ` | No | Why it has no layout, or no box for its text or a leader, when \`status\` doesn't already say it. |  |
| ` param_warnings ` | ` array ` of (` string `) | No | In the warn parameter-check mode: what the call's parameters got wrong. |  |
| ` point ` | ` array \| null ` | No | Where its leader ends, in the design's frame. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` warnings ` | ` array ` of (` string `) | No | What to know about it: a view edited since to leave out what its leader points at, or its text running off the paper. |  |
| ` why ` | ` string \| null ` | No | Why it is lost. |  |


### Structure: ` branches `

- ` Array item ` — [` BranchResult `](#output-json-schema-type-branchresult)

### Structure: ` candidates `

- ` Array item ` — [` CandidateResult `](#output-json-schema-type-candidateresult)

### Structure: ` fields `

- ` Array item ` — [` FieldResult `](#output-json-schema-type-fieldresult)

### Structure: ` layout `

- ` anyOf 1 ` — [` NoteLayoutResult `](#output-json-schema-type-notelayoutresult)
- ` anyOf 2 ` — ` null `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Structure: ` point `

- ` Array item ` — ` number `: format: ` "double" `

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


#### Output JSON Schema type BranchResult

` object `

One branch of a note, as the model has it now.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` exact ` | ` boolean ` | Yes | What it points at was found by exact history. |  |
| ` status ` | ` string ` | Yes | \`ok\`, \`ambiguous\`, \`suppressed\` or \`lost\`. |  |
| ` candidates ` | ` array ` of ([` CandidateResult `](#output-json-schema-type-candidateresult)) | No |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` point ` | ` array \| null ` | No | Where its leader ends, in the design's frame. | minItems: ` 3 `; maxItems: ` 3 ` |
| ` why ` | ` string \| null ` | No | Why it is lost. |  |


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

#### Output JSON Schema type FieldResult

` object `

One field a note, or a placed symbol's text, reads.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` key ` | ` string ` | Yes |  |  |
| ` source ` | ` string ` | Yes | \`component\`, \`drawing\`, \`sheet\`, \`revision\`, or \`prompt\` for a placed symbol's. |  |
| ` state ` | ` string ` | Yes | \`shown\`; \`empty\`: its source has no value for it; \`lost\`: its sheet documents a component the design no longer has; or \`unknown\`: its source has no such field. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` value ` | ` string \| null ` | No | What it shows, when shown. |  |
| ` why ` | ` string \| null ` | No | Why it is unknown. |  |


#### Output JSON Schema type LineEnd

` string `

Which end of a dimension line an arrow is at, by what the dimension measures and not by where it is drawn: the first is at the first thing it names (a baseline set's origin, the link's earlier point in a chain), and on a radius or a diameter at the rim nearest its text. enum: ` ["first", "second"] `


#### Output JSON Schema type NoteLayoutResult

` object `

Where a note's parts sit on its sheet, in paper millimetres from the sheet's lower-left corner (the frame of \`drawing.scene\`), as the sheet draws them.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` arrows ` | ` array ` of ([` ArrowResult `](#output-json-schema-type-arrowresult)) | Yes | Each leader's arrowhead, in the same order. |  |
| ` leaders ` | ` array ` of (` array ` of (` array ` of (` number `))) | Yes | Each leader found, in order (its anchor's first, then its branches'): from its arrow's tip through its elbow to its end by the text, its landing included, before the arrowhead stops its line at its base. |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` text_box ` | ` array \| null ` | No | Its set text's box (its lines' height and measured width): start and end along its foot, then end and start along its top. None when its text can't be set. | minItems: ` 4 `; maxItems: ` 4 ` |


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
    "BranchResult": {
      "description": "One branch of a note, as the model has it now.",
      "properties": {
        "candidates": {
          "items": {
            "$ref": "#/$defs/CandidateResult"
          },
          "type": "array"
        },
        "exact": {
          "description": "What it points at was found by exact history.",
          "type": "boolean"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "point": {
          "description": "Where its leader ends, in the design's frame.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": [
            "array",
            "null"
          ]
        },
        "status": {
          "description": "`ok`, `ambiguous`, `suppressed` or `lost`.",
          "type": "string"
        },
        "why": {
          "description": "Why it is lost.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "status",
        "exact"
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
    "FieldResult": {
      "description": "One field a note, or a placed symbol's text, reads.",
      "properties": {
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "key": {
          "type": "string"
        },
        "source": {
          "description": "`component`, `drawing`, `sheet`, `revision`, or `prompt` for a placed symbol's.",
          "type": "string"
        },
        "state": {
          "description": "`shown`; `empty`: its source has no value for it; `lost`: its sheet documents a component\nthe design no longer has; or `unknown`: its source has no such field.",
          "type": "string"
        },
        "value": {
          "description": "What it shows, when shown.",
          "type": [
            "string",
            "null"
          ]
        },
        "why": {
          "description": "Why it is unknown.",
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "source",
        "key",
        "state"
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
    "NoteLayoutResult": {
      "description": "Where a note's parts sit on its sheet, in paper millimetres from the sheet's lower-left corner (the\nframe of `drawing.scene`), as the sheet draws them.",
      "properties": {
        "arrows": {
          "description": "Each leader's arrowhead, in the same order.",
          "items": {
            "$ref": "#/$defs/ArrowResult"
          },
          "type": "array"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "leaders": {
          "description": "Each leader found, in order (its anchor's first, then its branches'): from its arrow's tip\nthrough its elbow to its end by the text, its landing included, before the arrowhead stops its\nline at its base.",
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
        "text_box": {
          "description": "Its set text's box (its lines' height and measured width): start and end along its foot, then\nend and start along its top. None when its text can't be set.",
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
          "type": [
            "array",
            "null"
          ]
        }
      },
      "required": [
        "leaders",
        "arrows"
      ],
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A note as the model has it now.",
  "properties": {
    "align": {
      "description": "Which end of its text sits at its place; absent for a note saved before alignments, whose block is centred\non it with its lines starting at the block's left edge.",
      "enum": [
        "left",
        "centre",
        "center",
        "right"
      ],
      "type": "string"
    },
    "branches": {
      "description": "Each branch, in order, as the model has it now: one lost loses only its own leader.",
      "items": {
        "$ref": "#/$defs/BranchResult"
      },
      "type": "array"
    },
    "candidates": {
      "items": {
        "$ref": "#/$defs/CandidateResult"
      },
      "type": "array"
    },
    "exact": {
      "description": "What it points at was found by exact history.",
      "type": "boolean"
    },
    "fields": {
      "description": "Each field it reads, in order, as its sheet reads it now.",
      "items": {
        "$ref": "#/$defs/FieldResult"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "layout": {
      "anyOf": [
        {
          "$ref": "#/$defs/NoteLayoutResult"
        },
        {
          "type": "null"
        }
      ],
      "description": "Where it sits on its sheet now, the model read as it is now; none when it isn't drawn."
    },
    "layout_why": {
      "description": "Why it has no layout, or no box for its text or a leader, when `status` doesn't already say it.",
      "type": [
        "string",
        "null"
      ]
    },
    "note": {
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "point": {
      "description": "Where its leader ends, in the design's frame.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "record": {
      "description": "The record, as the drawing saves it. It has no `align` for a note saved before alignments."
    },
    "status": {
      "description": "`ok`, `ambiguous`, `suppressed` or `lost`. A note that points at nothing is always `ok`.",
      "type": "string"
    },
    "text": {
      "description": "What it says now, each field read for its sheet: a field with no value says nothing.",
      "type": "string"
    },
    "warnings": {
      "description": "What to know about it: a view edited since to leave out what its leader points at, or its\ntext running off the paper.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "why": {
      "description": "Why it is lost.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "note",
    "record",
    "status",
    "exact",
    "text"
  ],
  "title": "NoteResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
anchor: {sheet: id or name}, {view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority)}, {edge: {view, edge}} or {corner: {view, corner}} (an edge or a corner as drawing.dimension.add takes it; its leader ends there), or {centre: {view, centre: {mark}, {line}, {line_end: {line, end: a or b}} or {circle}}} (a centre annotation of the view by id; its leader ends on the mark's or circle's centre, the line's own end, or the line's middle); at: [x, y] on paper in mm, from the sheet's lower-left corner or the view's centre; content: text, or [{text} or {field: {source: component|drawing|sheet|revision, key, format?}}]; cap_mm?: 0.5..100, its text height; wrap_mm?: 1..5000, the width on paper its lines wrap to, broken between words (a word wider than it stands alone; its own line breaks stay; default: none, each line as long as its text); align?: left (default: the text starts at `at`), centre (the text is centred on `at`) or right (the text ends at `at`), each line of several standing the same way; rotation?: degrees its text is turned anticlockwise about `at` (default 0: level), to run along an edge or a fold line; at_edge?: middle (default) or picked, where an edge anchor's leader ends: on the edge's middle, or at its `point`, kept as a part of the edge's length; branches?: [{edge}, {corner} or {centre: a centre annotation as the anchor names one}], more leaders of a note on a view, 16 leaders in all, its anchor's included → what drawing.note.inspect answers for it. Saved by name, never the point picked; on a view of another configuration it is picked on a scratch copy of the design in that configuration, the design left as it is; an edge or a corner on a part its view doesn't draw is refused. One undo step; the design's own model isn't evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.note.add",
  "label": "Add Note",
  "panel": "",
  "params": "anchor: {sheet: id or name}, {view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority)}, {edge: {view, edge}} or {corner: {view, corner}} (an edge or a corner as drawing.dimension.add takes it; its leader ends there), or {centre: {view, centre: {mark}, {line}, {line_end: {line, end: a or b}} or {circle}}} (a centre annotation of the view by id; its leader ends on the mark's or circle's centre, the line's own end, or the line's middle); at: [x, y] on paper in mm, from the sheet's lower-left corner or the view's centre; content: text, or [{text} or {field: {source: component|drawing|sheet|revision, key, format?}}]; cap_mm?: 0.5..100, its text height; wrap_mm?: 1..5000, the width on paper its lines wrap to, broken between words (a word wider than it stands alone; its own line breaks stay; default: none, each line as long as its text); align?: left (default: the text starts at `at`), centre (the text is centred on `at`) or right (the text ends at `at`), each line of several standing the same way; rotation?: degrees its text is turned anticlockwise about `at` (default 0: level), to run along an edge or a fold line; at_edge?: middle (default) or picked, where an edge anchor's leader ends: on the edge's middle, or at its `point`, kept as a part of the edge's length; branches?: [{edge}, {corner} or {centre: a centre annotation as the anchor names one}], more leaders of a note on a view, 16 leaders in all, its anchor's included → what drawing.note.inspect answers for it. Saved by name, never the point picked; on a view of another configuration it is picked on a scratch copy of the design in that configuration, the design left as it is; an edge or a corner on a part its view doesn't draw is refused. One undo step; the design's own model isn't evaluated.",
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
| 0.79.0 (current) | metadata changed | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | metadata changed | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified, output: modified |
| 0.61.0 | unchanged | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | output: modified |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | metadata changed | input: modified |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
