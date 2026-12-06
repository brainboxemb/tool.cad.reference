{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "inspect.overhang — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-inspect.overhang.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.overhang.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "AxisDir": {
        "anyOf": [
          {
            "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*[XYZxyz][\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
            "type": "string"
          },
          {
            "$ref": "#/$defs/Direction3"
          }
        ],
        "description": "An axis: X, Y or Z (any case), or a direction [x, y, z] that isn't zero."
      },
      "Direction3": {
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
        "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "angle": {
        "description": "Overhang limit in degrees from vertical, 0…90 inclusive. Default 45.",
        "format": "double",
        "maximum": 90.0,
        "minimum": 0.0,
        "type": [
          "number",
          "null"
        ]
      },
      "angle_tolerance_deg": {
        "description": "Additional angle a region may reach above the limit before being highlighted. Default 0.",
        "format": "double",
        "maximum": 90.0,
        "minimum": 0.0,
        "type": [
          "number",
          "null"
        ]
      },
      "clear": {
        "description": "Turn Overhang Analysis off.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "direction": {
        "$ref": "#/$defs/AxisDir",
        "description": "Build axis or nonzero build direction. Default +Z."
      }
    },
    "title": "OverhangParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "Analysis": {
        "oneOf": [
          {
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "stripes": {
                "format": "double",
                "type": "number"
              },
              "type": {
                "const": "zebra",
                "type": "string"
              }
            },
            "required": [
              "type",
              "stripes"
            ],
            "type": "object"
          },
          {
            "properties": {
              "angle": {
                "format": "double",
                "type": "number"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "pull": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "type": {
                "const": "draft",
                "type": "string"
              }
            },
            "required": [
              "type",
              "pull",
              "angle"
            ],
            "type": "object"
          },
          {
            "properties": {
              "angle": {
                "format": "double",
                "type": "number"
              },
              "angle_tolerance_deg": {
                "format": "double",
                "type": "number"
              },
              "direction": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "type": {
                "const": "overhang",
                "type": "string"
              }
            },
            "required": [
              "type",
              "direction",
              "angle",
              "angle_tolerance_deg"
            ],
            "type": "object"
          },
          {
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "radius": {
                "format": "double",
                "type": "number"
              },
              "type": {
                "const": "curvature",
                "type": "string"
              }
            },
            "required": [
              "type",
              "radius"
            ],
            "type": "object"
          },
          {
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "type": {
                "const": "environment",
                "type": "string"
              }
            },
            "required": [
              "type"
            ],
            "type": "object"
          },
          {
            "properties": {
              "dir": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "type": {
                "const": "access",
                "type": "string"
              }
            },
            "required": [
              "type",
              "dir"
            ],
            "type": "object"
          },
          {
            "description": "The thinnest and thickest wall wanted (mm), as given.",
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "max": {
                "format": "double",
                "type": [
                  "number",
                  "null"
                ]
              },
              "min": {
                "format": "double",
                "type": "number"
              },
              "type": {
                "const": "thickness",
                "type": "string"
              }
            },
            "required": [
              "type",
              "min",
              "max"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "analysis": {
        "anyOf": [
          {
            "$ref": "#/$defs/Analysis"
          },
          {
            "type": "null"
          }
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
      }
    },
    "required": [
      "analysis"
    ],
    "title": "AnalysisResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
