{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.symbol.place — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.symbol.place.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.symbol.place.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/AnchorParam/oneOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/CentrePickParam ` | See value pair 2 | See value pair 2 |
| ` /$defs/DrawingCentreCircleId ` | **Not present** | ` {"description": "Centre circle id, in lowercase Crockford base32", "pattern": "^[0-9a-hjkmnp-tv-z]{13}$", "type": "string"} ` |
| ` /$defs/DrawingCentreLineId ` | **Not present** | ` {"description": "Centre line id, in lowercase Crockford base32", "pattern": "^[0-9a-hjkmnp-tv-z]{13}$", "type": "string"} ` |
| ` /$defs/DrawingCentreMarkId ` | **Not present** | ` {"description": "Centre mark id, in lowercase Crockford base32", "pattern": "^[0-9a-hjkmnp-tv-z]{13}$", "type": "string"} ` |

#### Value pair 1: ` /$defs/AnchorParam/oneOf `

**0.74.0**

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

**0.75.0**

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
```

#### Value pair 2: ` /$defs/CentrePickParam `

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
