{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.distance_to_body — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.distance_to_body.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.distance_to_body.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
    "description": "Measure signed distances from world-space points to a closed, exact body.",
    "properties": {
      "body": {
        "description": "The body's name (1–512 UTF-8 bytes), including a placed copy's name for an occurrence.",
        "maxLength": 512,
        "minLength": 1,
        "type": "string"
      },
      "points": {
        "description": "One to 256 world-space points in mm. Coordinates must be finite and below 1e9 in size.",
        "items": {
          "$ref": "#/$defs/Point3"
        },
        "maxItems": 256,
        "minItems": 1,
        "type": "array"
      }
    },
    "required": [
      "body",
      "points"
    ],
    "title": "DistanceToBodyParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "BodyDistance": {
        "description": "Signed distance to the material boundary and a point attaining it.",
        "properties": {
          "closest": {
            "description": "Closest point on the trimmed surface, in world-space mm.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "distance_mm": {
            "description": "Negative in material, positive outside (including cavities), zero on the boundary at modelling tolerance.",
            "format": "double",
            "type": "number"
          },
          "face": {
            "description": "Persistent name from model.faces of a face containing the closest point.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "distance_mm",
          "closest",
          "face"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "Exact distances to the body's trimmed faces, in input order.",
    "properties": {
      "body": {
        "description": "The body's world-space name.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "results": {
        "description": "One answer per input point.",
        "items": {
          "$ref": "#/$defs/BodyDistance"
        },
        "type": "array"
      }
    },
    "required": [
      "body",
      "results"
    ],
    "title": "DistanceToBodyResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
