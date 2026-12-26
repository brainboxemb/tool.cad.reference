{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.weight_range — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.tspline.weight_range.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.weight_range.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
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
    "description": "Read the factors control points' weights of a T-spline Surface may be scaled by.",
    "properties": {
      "feature": {
        "$ref": "#/$defs/IdOrName",
        "description": "The T-spline Surface feature, by id or name."
      },
      "points": {
        "description": "The control points, each picked by a world point: the control point nearest it.",
        "items": {
          "$ref": "#/$defs/Point3"
        },
        "maxItems": 16384,
        "minItems": 1,
        "type": "array"
      }
    },
    "required": [
      "feature",
      "points"
    ],
    "title": "WeightRangeParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The factors picked control points' weights may be scaled by (`surface.tspline.weight`'s `by`):\nevery factor from `min` to `max` keeps every weight within 1/8 to 8, the hidden frame points'\nincluded, and the cage well formed. `min` is at most 1 and `max` at least 1.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "max": {
        "description": "The largest factor.",
        "format": "double",
        "type": "number"
      },
      "min": {
        "description": "The smallest factor.",
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "min",
      "max"
    ],
    "title": "TsplineWeightRange",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
