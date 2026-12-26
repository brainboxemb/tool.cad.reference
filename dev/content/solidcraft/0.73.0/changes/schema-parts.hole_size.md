{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "parts.hole_size — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-parts.hole_size.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/parts.hole_size.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "BorePick": {
        "properties": {
          "body": {
            "type": "string"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "point": {
            "$ref": "#/$defs/Point3"
          },
          "type": {
            "$ref": "#/$defs/BorePickKind"
          }
        },
        "required": [
          "type",
          "body",
          "index",
          "point"
        ],
        "type": "object"
      },
      "BorePickKind": {
        "enum": [
          "edge",
          "face"
        ],
        "type": "string"
      },
      "Point3": {
        "anyOf": [
          {
            "items": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "y": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "z": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              }
            },
            "required": [
              "x",
              "y",
              "z"
            ],
            "type": "object"
          }
        ],
        "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "The size the hole a pick names was made for, in one family: what `parts.insert` makes there\nwhen it is given no `size`.",
    "properties": {
      "family": {
        "description": "The family, as `parts.library` lists it.",
        "type": "string"
      },
      "picks": {
        "description": "One face or edge selection on a hole's bore wall or rim (the first pick is answered).",
        "items": {
          "$ref": "#/$defs/BorePick"
        },
        "maxItems": 1000,
        "minItems": 1,
        "type": "array"
      }
    },
    "required": [
      "family"
    ],
    "title": "PartsHoleSizeParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "diameter": {
        "description": "The hole's diameter (mm).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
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
      "size": {
        "description": "The family's size the hole was made for, when one fits it.",
        "type": [
          "string",
          "null"
        ]
      },
      "thread": {
        "description": "The thread the hole's own feature taps it with, when one does.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "title": "PartsHoleSize",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
