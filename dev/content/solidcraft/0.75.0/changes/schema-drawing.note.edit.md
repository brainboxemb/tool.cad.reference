{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.note.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.note.edit.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.note.edit.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/BranchParam/description ` | ` "Another leader of a note on a view, picked as its anchor's edge or corner is." ` | ` "Another leader of a note on a view, picked as its anchor's edge, corner or centre annotation is." ` |
| ` /$defs/BranchParam/oneOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/CentrePickParam ` | See value pair 3 | See value pair 3 |
| ` /$defs/DrawingCentreCircleId ` | **Not present** | ` {"description": "Centre circle id, in lowercase Crockford base32", "pattern": "^[0-9a-hjkmnp-tv-z]{13}$", "type": "string"} ` |
| ` /$defs/DrawingCentreLineId ` | **Not present** | ` {"description": "Centre line id, in lowercase Crockford base32", "pattern": "^[0-9a-hjkmnp-tv-z]{13}$", "type": "string"} ` |
| ` /$defs/DrawingCentreMarkId ` | **Not present** | ` {"description": "Centre mark id, in lowercase Crockford base32", "pattern": "^[0-9a-hjkmnp-tv-z]{13}$", "type": "string"} ` |

#### Value pair 2: ` /$defs/BranchParam/oneOf `

**0.74.0**

```json
[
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
  }
]
```

**0.75.0**

```json
[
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
```

#### Value pair 3: ` /$defs/CentrePickParam `

**0.74.0**

Not present.

**0.75.0**

```json
{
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
