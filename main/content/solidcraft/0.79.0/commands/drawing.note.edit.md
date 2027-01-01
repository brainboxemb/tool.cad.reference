{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.note.edit",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.note.edit.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.note.edit.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.note.edit.json)

## Input JSON Schema

What \`drawing.note.edit\` takes: the note, and what to change.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` note ` | [` DrawingNoteId `](#input-json-schema-type-drawingnoteid) | Yes |  |  |
| ` set ` | [` NoteSet `](#input-json-schema-type-noteset) | Yes |  |  |


### Referenced types

#### Input JSON Schema type BranchParam

` object ` \| ` object ` \| ` object `

Another leader of a note on a view, picked as its anchor's edge, corner or centre annotation is.

- ` oneOf 1 ` — ` object `: Its leader ends on the edge's middle.
    - ` edge ` — [` DrawingDimensionEdge `](#input-json-schema-type-drawingdimensionedge) (required in this object)
- ` oneOf 2 ` — ` object `: Its leader ends on the corner or the centre.
    - ` corner ` — [` DrawingDimensionCorner `](#input-json-schema-type-drawingdimensioncorner) (required in this object)
- ` oneOf 3 ` — ` object `: Its leader ends on a centre annotation of the note's view, as an anchor's does.
    - ` centre ` — [` CentrePickParam `](#input-json-schema-type-centrepickparam) (required in this object)

#### Input JSON Schema type BranchesSet

` object `

The branches an edit takes out and adds, as a dimension set's targets edit does.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` add ` | ` array ` of ([` BranchParam `](#input-json-schema-type-branchparam)) | No | Branches added after those that stay. |  |
| ` remove ` | ` array ` of (` integer `) | No | Branches taken out, by their numbers from 0 as the list is now; each once. | default: ` [] ` |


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

#### Input JSON Schema type DrawingNoteId

` string `

A note's id: 13 characters of lowercase Crockford base32.


#### Input JSON Schema type NoteContent

` string ` \| ` array<not specified> `

What a note says: plain text, or a list of \{text\} and \{field: \{source: component\|drawing\|sheet\|revision, key, format?\}\}.

- ` anyOf 1 ` — ` string `
- ` anyOf 2 ` — ` array<not specified> `

#### Input JSON Schema type NoteSet

` object `

What \`drawing.note.edit\` changes, each only when given. What a note belongs to isn't one of them: to point at something else, add a new one.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` align ` | ` string ` | No | Which end of its text sits at its place: \`left\`, \`centre\` or \`right\`. | enum: ` ["left", "centre", "center", "right"] ` |
| ` at ` | ` array ` of (` number `) | No |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` branches ` | [` BranchesSet `](#input-json-schema-type-branchesset) | No |  |  |
| ` cap_mm ` | ` number \| null ` | No | Its text height, or \`null\` for the drawing's. | format: ` "double" ` |
| ` content ` | [` NoteContent `](#input-json-schema-type-notecontent) | No |  |  |
| ` rotation ` | ` number ` | No | How far its text is turned about its place, in degrees anticlockwise; 0 makes it level again. | format: ` "double" ` |
| ` wrap_mm ` | ` number \| null ` | No | The width its lines wrap to, or \`null\` for lines as long as its text. | format: ` "double" ` |


### Exact Input JSON Schema

```json
{
  "$defs": {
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
    "BranchesSet": {
      "additionalProperties": false,
      "description": "The branches an edit takes out and adds, as a dimension set's targets edit does.",
      "properties": {
        "add": {
          "description": "Branches added after those that stay.",
          "items": {
            "$ref": "#/$defs/BranchParam"
          },
          "type": "array"
        },
        "remove": {
          "default": [],
          "description": "Branches taken out, by their numbers from 0 as the list is now; each once.",
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        }
      },
      "type": "object"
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
    "DrawingNoteId": {
      "description": "A note's id: 13 characters of lowercase Crockford base32.",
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
    },
    "NoteSet": {
      "additionalProperties": false,
      "description": "What `drawing.note.edit` changes, each only when given. What a note belongs to isn't one of them:\nto point at something else, add a new one.",
      "properties": {
        "align": {
          "description": "Which end of its text sits at its place: `left`, `centre` or `right`.",
          "enum": [
            "left",
            "centre",
            "center",
            "right"
          ],
          "type": "string"
        },
        "at": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "branches": {
          "$ref": "#/$defs/BranchesSet"
        },
        "cap_mm": {
          "description": "Its text height, or `null` for the drawing's.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        },
        "content": {
          "$ref": "#/$defs/NoteContent"
        },
        "rotation": {
          "description": "How far its text is turned about its place, in degrees anticlockwise; 0 makes it level again.",
          "format": "double",
          "type": "number"
        },
        "wrap_mm": {
          "description": "The width its lines wrap to, or `null` for lines as long as its text.",
          "format": "double",
          "type": [
            "number",
            "null"
          ]
        }
      },
      "type": "object"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.note.edit` takes: the note, and what to change.",
  "properties": {
    "note": {
      "$ref": "#/$defs/DrawingNoteId"
    },
    "set": {
      "$ref": "#/$defs/NoteSet"
    }
  },
  "required": [
    "note",
    "set"
  ],
  "title": "EditParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

What \`drawing.note.edit\` returns.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` changed ` | ` array ` of (` string `) | Yes | The fields the edit changed. |  |
| ` note ` | ` string ` | Yes |  |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` changed `

- ` Array item ` — ` string `

### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `drawing.note.edit` returns.",
  "properties": {
    "changed": {
      "description": "The fields the edit changed.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "note": {
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "note",
    "changed"
  ],
  "title": "EditResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
note: its id; set: {at?: [x, y], content?, cap_mm?: a height, or null for the drawing's, wrap_mm?: a width, or null for lines as long as their text, align?: left, centre or right, rotation?: degrees anticlockwise about `at`, 0 for level, branches?: {remove?: [numbers from 0 as the list is now, each once], add?: [{edge}, {corner} or {centre}], after those that stay}} → {note, changed: [fields]}. What it belongs to stays: to point at something else, add a new one. One undo step, none when nothing changes; only a branch added on a view of another configuration evaluates, a scratch copy of the design.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "edit",
  "id": "drawing.note.edit",
  "label": "Edit Note",
  "panel": "",
  "params": "note: its id; set: {at?: [x, y], content?, cap_mm?: a height, or null for the drawing's, wrap_mm?: a width, or null for lines as long as their text, align?: left, centre or right, rotation?: degrees anticlockwise about `at`, 0 for level, branches?: {remove?: [numbers from 0 as the list is now, each once], add?: [{edge}, {corner} or {centre}], after those that stay}} → {note, changed: [fields]}. What it belongs to stays: to point at something else, add a new one. One undo step, none when nothing changes; only a branch added on a view of another configuration evaluates, a scratch copy of the design.",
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
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | unchanged | unchanged |
| 0.48.1 | metadata changed | input: modified, output: modified |
| 0.45.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
