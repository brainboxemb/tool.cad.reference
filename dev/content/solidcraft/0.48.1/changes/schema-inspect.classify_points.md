{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "inspect.classify_points — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-inspect.classify_points.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/inspect.classify_points.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "FaceRef": {
        "anyOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "properties": {
              "point": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "point"
            ],
            "type": "object"
          },
          {
            "maxLength": 512,
            "minLength": 1,
            "type": "string"
          }
        ],
        "description": "A face: a point in mm on it ([x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}), or its name as model.faces lists it (at most 512 bytes of UTF-8)."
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
    "description": "Classify world-space points against an exact body at its modelling tolerance.",
    "properties": {
      "body": {
        "description": "The body's name (1–512 UTF-8 bytes), including a placed copy's name for an occurrence.",
        "maxLength": 512,
        "minLength": 1,
        "type": "string"
      },
      "face": {
        "$ref": "#/$defs/FaceRef",
        "description": "A face name from model.faces or a point on the face, in world coordinates.\nDefault: the first face in model.faces order containing each boundary point.\nSelects the normal's face for every `on` point; inside/outside classes remain body-wide."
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
    "title": "ClassifyPointsParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ClassifiedPoint": {
        "description": "A point's relation to material, with the named face and outward unit normal on its boundary.",
        "oneOf": [
          {
            "description": "In the body's material.",
            "properties": {
              "class": {
                "const": "inside",
                "type": "string"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              }
            },
            "required": [
              "class"
            ],
            "type": "object"
          },
          {
            "description": "Outside the body or in a hole or cavity.",
            "properties": {
              "class": {
                "const": "outside",
                "type": "string"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              }
            },
            "required": [
              "class"
            ],
            "type": "object"
          },
          {
            "description": "On a trimmed boundary face within the body's modelling tolerance.",
            "properties": {
              "class": {
                "const": "on",
                "type": "string"
              },
              "face": {
                "description": "Persistent face name, as model.faces lists it.",
                "type": "string"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "normal": {
                "description": "Outward unit normal in world coordinates, away from material (into a hole).",
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              }
            },
            "required": [
              "class",
              "face",
              "normal"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "Exact point classes, in input order.",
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
        "description": "One answer per input point. A cavity is outside the material.",
        "items": {
          "$ref": "#/$defs/ClassifiedPoint"
        },
        "type": "array"
      }
    },
    "required": [
      "body",
      "results"
    ],
    "title": "ClassifyPointsResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
