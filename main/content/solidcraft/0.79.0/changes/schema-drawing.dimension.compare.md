{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension.compare — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-drawing.dimension.compare.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.dimension.compare.md)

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
    "description": "One reviewed pair. A match is never inferred from a number, a label or proximity.",
    "properties": {
      "constraint": {
        "type": "string"
      },
      "dimension": {
        "$ref": "#/$defs/DrawingDimensionId"
      },
      "path": {
        "description": "Reviewed occurrence path from the root, explicitly [] for the root itself.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "plane": {
        "description": "Annotation plane and the dimension constraint on it (annotation.list).",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "sheet": {
        "description": "Sheet and view ids from drawing.inspect in the open drawing.",
        "type": "string"
      },
      "view": {
        "type": "string"
      }
    },
    "required": [
      "plane",
      "constraint",
      "sheet",
      "view",
      "dimension",
      "path"
    ],
    "title": "CompareParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ComparisonStatus": {
        "enum": [
          "equivalent",
          "changed",
          "ambiguous",
          "unresolved"
        ],
        "type": "string"
      },
      "DimensionReading": {
        "description": "Unrounded values, in mm or degrees. Limits are absolute, even for signed deviations.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "lower": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "nominal": {
            "format": "double",
            "type": "number"
          },
          "upper": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "required": [
          "nominal",
          "lower",
          "upper"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "One comparison, scoped to the explicit match. No differences are claimed without both readings.",
    "properties": {
      "constraint": {
        "type": "string"
      },
      "differences": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "dimension": {
        "type": "string"
      },
      "drawing": {
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "model": {
        "anyOf": [
          {
            "$ref": "#/$defs/DimensionReading"
          },
          {
            "type": "null"
          }
        ]
      },
      "model_unit": {
        "type": "string"
      },
      "on_sheet": {
        "anyOf": [
          {
            "$ref": "#/$defs/DimensionReading"
          },
          {
            "type": "null"
          }
        ]
      },
      "path": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "plane": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "scale": {
        "description": "Effective paper to model ratio. Never applied to a measured model length.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "sheet": {
        "type": "string"
      },
      "sheet_unit": {
        "type": "string"
      },
      "status": {
        "$ref": "#/$defs/ComparisonStatus"
      },
      "unit": {
        "description": "Common unit of both readings.",
        "type": [
          "string",
          "null"
        ]
      },
      "view": {
        "type": "string"
      },
      "why": {
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "drawing",
      "sheet",
      "view",
      "dimension",
      "plane",
      "constraint",
      "path",
      "status",
      "why",
      "scale",
      "model_unit",
      "sheet_unit",
      "unit",
      "model",
      "on_sheet",
      "differences"
    ],
    "title": "ComparisonResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
