{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.break.preview — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.break.preview.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.break.preview.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "BreakBand": {
        "additionalProperties": false,
        "properties": {
          "end": {
            "format": "double",
            "type": "number"
          },
          "gap_mm": {
            "format": "double",
            "type": "number"
          },
          "start": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "start",
          "end",
          "gap_mm"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "angle_rad": {
        "description": "Angle of all break lines, anticlockwise in radians.",
        "format": "double",
        "type": "number"
      },
      "breaks": {
        "default": [],
        "description": "At most 64 disjoint bands along the cut normal; gaps are paper mm along the shortening axis.",
        "items": {
          "$ref": "#/$defs/BreakBand"
        },
        "type": "array"
      },
      "lines": {
        "default": [],
        "description": "At most 2,000 original straight segments. Curves must not be silently approximated.",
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
      "paper_points": {
        "default": [],
        "description": "At most 2,000 displayed points to map back for picking; gaps return null.",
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
      "scale": {
        "description": "Paper:model scale, such as 1:2.",
        "type": "string"
      },
      "shortening_axis": {
        "default": [
          1.0,
          0.0
        ],
        "description": "Alignment/shortening axis, normalized by the map. Defaults to horizontal.",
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
      "angle_rad",
      "scale"
    ],
    "title": "PreviewParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "BreakBand": {
        "additionalProperties": false,
        "properties": {
          "end": {
            "format": "double",
            "type": "number"
          },
          "gap_mm": {
            "format": "double",
            "type": "number"
          },
          "start": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "start",
          "end",
          "gap_mm"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "breaks": {
        "items": {
          "$ref": "#/$defs/BreakBand"
        },
        "type": "array"
      },
      "gaps": {
        "description": "Displayed intervals along `normal`, rather than distances along `shortening_axis`.",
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
      "lines": {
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
      "model_points": {
        "items": {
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
        "type": "array"
      },
      "normal": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "shortening_axis": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "shortening_mm": {
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "normal",
      "shortening_axis",
      "shortening_mm",
      "breaks",
      "gaps",
      "lines",
      "model_points"
    ],
    "title": "PreviewResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
