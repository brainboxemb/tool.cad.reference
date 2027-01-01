{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "canvas.check_dimensions — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-canvas.check_dimensions.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/canvas.check_dimensions.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "TracedLength": {
        "additionalProperties": false,
        "description": "A length the reviewer read between two traced lines. No length is inferred from pixels.",
        "properties": {
          "confirmed": {
            "description": "Must be true for each reading, including the overall length.",
            "type": "boolean"
          },
          "from": {
            "description": "Sketch line ids in station order.",
            "type": "string"
          },
          "mm": {
            "description": "Positive length in millimetres.",
            "format": "double",
            "type": "number"
          },
          "pixel": {
            "description": "Position of the value in the upright source image, from the top left, before canvas flips.",
            "items": {
              "format": "uint32",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "to": {
            "type": "string"
          }
        },
        "required": [
          "from",
          "to",
          "pixel",
          "mm",
          "confirmed"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Compare consecutive readings with the overall reading on the same image.",
    "properties": {
      "canvas": {
        "description": "Numeric id returned by canvas.insert.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "chain": {
        "description": "Two to 256 readings, with each starting on the preceding one's end line.",
        "items": {
          "$ref": "#/$defs/TracedLength"
        },
        "type": "array"
      },
      "overall": {
        "$ref": "#/$defs/TracedLength",
        "description": "From the first line to the last."
      },
      "sketch": {
        "description": "Id of the model sketch on the canvas plane.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "canvas",
      "sketch",
      "chain",
      "overall"
    ],
    "title": "TracedDimensions",
    "type": "object"
  },
  "output": {
    "$defs": {
      "TracedDimensions": {
        "additionalProperties": false,
        "description": "Compare consecutive readings with the overall reading on the same image.",
        "properties": {
          "canvas": {
            "description": "Numeric id returned by canvas.insert.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "chain": {
            "description": "Two to 256 readings, with each starting on the preceding one's end line.",
            "items": {
              "$ref": "#/$defs/TracedLength"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "overall": {
            "$ref": "#/$defs/TracedLength",
            "description": "From the first line to the last."
          },
          "sketch": {
            "description": "Id of the model sketch on the canvas plane.",
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "canvas",
          "sketch",
          "chain",
          "overall"
        ],
        "type": "object"
      },
      "TracedLength": {
        "additionalProperties": false,
        "description": "A length the reviewer read between two traced lines. No length is inferred from pixels.",
        "properties": {
          "confirmed": {
            "description": "Must be true for each reading, including the overall length.",
            "type": "boolean"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "from": {
            "description": "Sketch line ids in station order.",
            "type": "string"
          },
          "mm": {
            "description": "Positive length in millimetres.",
            "format": "double",
            "type": "number"
          },
          "pixel": {
            "description": "Position of the value in the upright source image, from the top left, before canvas flips.",
            "items": {
              "format": "uint32",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "to": {
            "type": "string"
          }
        },
        "required": [
          "from",
          "to",
          "pixel",
          "mm",
          "confirmed"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "mismatch": {
        "description": "Only present when the sum disagrees with the overall length.",
        "type": [
          "string",
          "null"
        ]
      },
      "readings": {
        "$ref": "#/$defs/TracedDimensions",
        "description": "The original readings and sources, ready to check again."
      },
      "sum_mm": {
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "readings",
      "sum_mm"
    ],
    "title": "DimensionCheck",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
