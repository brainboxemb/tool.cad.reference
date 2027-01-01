{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "drawing.symbol.place",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/drawing.symbol.place.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/drawing.symbol.place.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/drawing.symbol.place.json)

## Input JSON Schema

What \`drawing.symbol.place\` takes.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` anchor ` | [` AnchorParam `](#input-json-schema-type-anchorparam) | Yes |  |  |
| ` at ` | ` array ` of (` number `) | Yes | Where its insertion point sits on paper, in millimetres from its sheet's lower-left corner, or from its view's centre. | minItems: ` 2 `; maxItems: ` 2 ` |
| ` symbol ` | [` DrawingSymbolId `](#input-json-schema-type-drawingsymbolid) | Yes |  |  |
| ` angle ` | ` number ` | No | Its turn about its insertion point, counter-clockwise, in degrees. | default: ` 0.0 `; format: ` "double" ` |
| ` answers ` | ` object ` | No | The text each of its prompts shows here, by key. | default: ` {} ` |
| ` scale ` | ` number ` | No | Its pieces' millimetres times this: 0.01 to 100. | default: ` 1.0 `; format: ` "double" ` |


### Structure: ` at `

- ` Array item ` — ` number `: format: ` "double" `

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

#### Input JSON Schema type DrawingSymbolId

` string `

A symbol's id: 13 characters of lowercase Crockford base32.


#### Input JSON Schema type DrawingViewId

` string `

An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.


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
    "DrawingSymbolId": {
      "description": "A symbol's id: 13 characters of lowercase Crockford base32.",
      "type": "string"
    },
    "DrawingViewId": {
      "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "What `drawing.symbol.place` takes.",
  "properties": {
    "anchor": {
      "$ref": "#/$defs/AnchorParam"
    },
    "angle": {
      "default": 0.0,
      "description": "Its turn about its insertion point, counter-clockwise, in degrees.",
      "format": "double",
      "type": "number"
    },
    "answers": {
      "additionalProperties": {
        "type": "string"
      },
      "default": {},
      "description": "The text each of its prompts shows here, by key.",
      "type": "object"
    },
    "at": {
      "description": "Where its insertion point sits on paper, in millimetres from its sheet's lower-left corner,\nor from its view's centre.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "scale": {
      "default": 1.0,
      "description": "Its pieces' millimetres times this: 0.01 to 100.",
      "format": "double",
      "type": "number"
    },
    "symbol": {
      "$ref": "#/$defs/DrawingSymbolId"
    }
  },
  "required": [
    "symbol",
    "anchor",
    "at"
  ],
  "title": "PlaceParams",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Output JSON Schema

A placement as the drawing has it.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` placement ` | ` string ` | Yes |  |  |
| ` record ` | ` not specified ` | Yes | The record, as the drawing saves it (its angle in radians). |  |
| ` finished_sketch ` | ` string ` | No | Name of the sketch finished before this edit started. |  |
| ` param_warnings ` | ` array ` of (` string `) | No |  |  |


### Structure: ` param_warnings `

- ` Array item ` — ` string `

### Exact Output JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "A placement as the drawing has it.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "param_warnings": {
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "placement": {
      "type": "string"
    },
    "record": {
      "description": "The record, as the drawing saves it (its angle in radians)."
    }
  },
  "required": [
    "placement",
    "record"
  ],
  "title": "PlacedResult",
  "type": "object"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Registry metadata

Native parameter summary:

```text
symbol: its id; anchor: as drawing.note.add takes it ({sheet}, {view}, {edge: {view, edge}} or {corner: {view, corner}}); at: [x, y], where its insertion point sits on paper in mm, from the sheet's lower-left corner or the view's centre; scale?: 0.01..100 (1); angle?: degrees counter-clockwise about its insertion point (0); answers?: {prompt: text}, each one of its prompts, one line → {placement, record (its angle in radians)}. Placed by id: a changed definition changes every placement. One undo step; no model is evaluated.
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "new",
  "id": "drawing.symbol.place",
  "label": "Place Symbol",
  "panel": "",
  "params": "symbol: its id; anchor: as drawing.note.add takes it ({sheet}, {view}, {edge: {view, edge}} or {corner: {view, corner}}); at: [x, y], where its insertion point sits on paper in mm, from the sheet's lower-left corner or the view's centre; scale?: 0.01..100 (1); angle?: degrees counter-clockwise about its insertion point (0); answers?: {prompt: text}, each one of its prompts, one line → {placement, record (its angle in radians)}. Placed by id: a changed definition changes every placement. One undo step; no model is evaluated.",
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
| 0.79.0 (current) | unchanged | input: modified |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | input: modified |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | input: modified |
| 0.61.0 | unchanged | input: modified |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | added | not compared |

Metadata changes are not a compatibility guarantee.
