{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "inspect.thickness — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-inspect.thickness.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.thickness.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "LengthExpr": {
        "anyOf": [
          {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          {
            "maxLength": 4096,
            "minLength": 1,
            "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
            "type": "string"
          }
        ],
        "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "clear": {
        "type": [
          "boolean",
          "null"
        ]
      },
      "max": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The thickest wall wanted: a number in the design's length unit, or an expression. More than\n`min` and less than 1e6 mm. Default none."
      },
      "min": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The thinnest wall wanted: a number in the design's length unit, or an expression. More\nthan 0 and less than 1e6 mm. Default 1 mm."
      }
    },
    "title": "ThicknessParams",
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
      },
      "BodyPlace": {
        "description": "The thinnest place of every body measured.",
        "properties": {
          "body": {
            "type": "string"
          },
          "face": {
            "description": "The body face the point is on.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "point": {
            "description": "The point on the body's surface, in world coordinates (mm).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "thickness": {
            "description": "The thickness there (mm).",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "body",
          "thickness",
          "point",
          "face"
        ],
        "type": "object"
      },
      "BodyThickness": {
        "description": "What a Thickness analysis measured on one body.",
        "properties": {
          "above_max": {
            "description": "How many of the points measured are thicker than `max`, when there is one.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "below_min": {
            "description": "How many of the points measured are thinner than `min`.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "body": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "measured": {
            "description": "Points measured: the positions of the body's display mesh.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "skipped": {
            "description": "Why nothing was measured on the body, if nothing was (a surface body, a mesh body, too\nmany points).",
            "type": [
              "string",
              "null"
            ]
          },
          "thickest": {
            "anyOf": [
              {
                "$ref": "#/$defs/ThicknessPlace"
              },
              {
                "type": "null"
              }
            ],
            "description": "The thickest of the points measured."
          },
          "thinnest": {
            "anyOf": [
              {
                "$ref": "#/$defs/ThicknessPlace"
              },
              {
                "type": "null"
              }
            ],
            "description": "The thinnest of the points measured."
          },
          "unmeasured": {
            "description": "Points that could not be measured.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "body",
          "measured",
          "unmeasured",
          "thinnest",
          "thickest",
          "below_min"
        ],
        "type": "object"
      },
      "ThicknessPlace": {
        "description": "A point a Thickness analysis measured at.",
        "properties": {
          "face": {
            "description": "The body face the point is on.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "point": {
            "description": "The point on the body's surface, in world coordinates (mm).",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "thickness": {
            "description": "The thickness there (mm).",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "thickness",
          "point",
          "face"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `inspect.thickness` returns.",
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
      "bodies": {
        "description": "Each shown body, as measured.",
        "items": {
          "$ref": "#/$defs/BodyThickness"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "left_out": {
        "description": "The shown bodies past the 64 one call measures, by name: not in `bodies` or `thinnest`\n(the viewport still shades them).",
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
      },
      "thinnest": {
        "anyOf": [
          {
            "$ref": "#/$defs/BodyPlace"
          },
          {
            "type": "null"
          }
        ],
        "description": "The thinnest place of all the bodies measured."
      }
    },
    "required": [
      "analysis"
    ],
    "title": "ThicknessResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
