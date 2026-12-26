{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.dimension.snaps — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.dimension.snaps.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.dimension.snaps.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingDimensionId": {
        "description": "A dimension's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.dimension.snaps` takes: the dimension being dragged.",
    "properties": {
      "by_mm": {
        "default": null,
        "description": "How far, `[x, y]` in millimetres of paper, a drag has taken its text without moving it yet (a\ndrag the sheet shows where it goes): the snaps are those it has once `drawing.object.move`\nmoves it that far. Left out, or `[0, 0]`: where it is.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": [
          "array",
          "null"
        ]
      },
      "dimension": {
        "$ref": "#/$defs/DrawingDimensionId"
      }
    },
    "required": [
      "dimension"
    ],
    "title": "SnapsParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "SnapResult": {
        "description": "One place a dragged dimension's text snaps to (#29986).",
        "properties": {
          "at_mm": {
            "description": "How far across its line (along `unit` turned a quarter left), or along it, from the sheet's\nlower-left corner, in paper mm, for its text's centre.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "fraction": {
            "description": "A fraction's numerator and denominator, of the gap between two parallel dimensions.",
            "items": {
              "format": "uint8",
              "maximum": 255,
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": [
              "array",
              "null"
            ]
          },
          "kind": {
            "description": "`part_offset`, `spacing`, `fraction` or `centre`.",
            "type": "string"
          },
          "steps": {
            "description": "A spacing's count of spacings from the parallel dimension beside it.",
            "format": "uint8",
            "maximum": 255,
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          }
        },
        "required": [
          "at_mm",
          "kind"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.dimension.snaps` answers: where a dimension's text snaps while it is dragged.",
    "properties": {
      "across": {
        "description": "The places across its line, in order.",
        "items": {
          "$ref": "#/$defs/SnapResult"
        },
        "type": "array"
      },
      "along": {
        "description": "The places along its line: the middle between its extension lines.",
        "items": {
          "$ref": "#/$defs/SnapResult"
        },
        "type": "array"
      },
      "dimension": {
        "type": "string"
      },
      "extensions_mm": {
        "description": "Its extension lines on the sheet now, each its two ends.",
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
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "lines_mm": {
        "description": "Its dimension line on the sheet now, each piece its two ends (two when its text breaks it).",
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
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": "array"
      },
      "reach_mm": {
        "description": "The outermost point it measures on its line's side, across the line (along `unit` turned a\nquarter anticlockwise), in paper mm: the places are for that side. None without extension lines.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "text_mm": {
        "description": "Its text's centre on the sheet now, which the places are for; none when it has no snaps.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": [
          "array",
          "null"
        ]
      },
      "unit": {
        "description": "The unit direction of its line on the sheet; none when it has no snaps.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": [
          "array",
          "null"
        ]
      }
    },
    "required": [
      "dimension",
      "across",
      "along",
      "lines_mm",
      "extensions_mm"
    ],
    "title": "SnapsResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
