{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.center_mark.align — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.center_mark.align.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.center_mark.align.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingCentreMarkId": {
        "description": "Centre mark id, in lowercase Crockford base32",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Centre marks of one view turned to lie along a straight edge, or put back on the sheet's axes.",
    "properties": {
      "edge": {
        "anyOf": [
          {
            "$ref": "#/$defs/DrawingDimensionEdge"
          },
          {
            "type": "null"
          }
        ],
        "description": "The straight edge they lie along, drawn in their view; left out or null puts them back on\nthe sheet's axes."
      },
      "marks": {
        "description": "The marks, each once, all on one view.",
        "items": {
          "$ref": "#/$defs/DrawingCentreMarkId"
        },
        "type": "array"
      }
    },
    "required": [
      "marks"
    ],
    "title": "AlignParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The marks an alignment named, and those whose alignment it changed.",
    "properties": {
      "changed": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "marks": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "marks",
      "changed"
    ],
    "title": "AlignResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
