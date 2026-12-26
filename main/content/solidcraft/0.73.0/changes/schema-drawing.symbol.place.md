{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.symbol.place — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.symbol.place.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.symbol.place.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/AnchorParam/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/DrawingDimensionCorner/description ` | See value pair 2 | See value pair 2 |
| ` /$defs/DrawingViewId/description ` | ` "A view's id: 13 characters of lowercase Crockford base32." ` | ` "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms." ` |
| ` /$defs/DrawingViewId/pattern ` | ` "^[0-9a-hjkmnp-tv-z]{13}$" ` | **Not present** |

#### Value pair 1: ` /$defs/AnchorParam/oneOf `

**0.61.0**

```json
[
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
            "$ref": "#/$defs/DrawingViewId"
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
            "$ref": "#/$defs/DrawingViewId"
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
  }
]
```

**0.73.0**

```json
[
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
  }
]
```

#### Value pair 2: ` /$defs/DrawingDimensionCorner/description `

**0.61.0**

```json
"A corner: a point [x, y, z] in the design's frame, or {point}, {edges: [2 to 16 edges that meet there]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
```

**0.73.0**

```json
"A corner: a point [x, y, z] in the design's frame, or {point} (on a dimension measured horizontally, vertically or along a direction, a point where no corner is can be the outermost point of a circle or an arc that way, or the other way, saved as that edge), {edges: [2 to 16 edges that meet there, or one edge: its end that no other edge reaches, as a dome's tip on its axis]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), {midpoint: a straight edge} for its middle, {extreme: an edge that is a circle or an arc, side: \"low\" or \"high\"} for its point least far or farthest along a dimension's direction (horizontally, vertically or along a direction; only drawing.dimension.add and a set's new targets, and not on a section view), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
```

Native metadata comparison only; runtime compatibility is not verified.
