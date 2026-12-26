{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.section.measure — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-inspect.section.measure.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.section.measure.md)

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
      },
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
      },
      "Plane": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          {
            "properties": {
              "normal": {
                "$ref": "#/$defs/AxisDir"
              },
              "origin": {
                "anyOf": [
                  {
                    "$ref": "#/$defs/Point3"
                  },
                  {
                    "type": "null"
                  }
                ]
              }
            },
            "required": [
              "normal"
            ],
            "type": "object"
          }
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
      },
      "StringList": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 10000,
            "type": "array"
          }
        ],
        "description": "A name, or a list of names."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Measure where a plane cuts the bodies (`inspect.section.measure`), without showing a section.",
    "properties": {
      "at": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "World coordinate on a named plane's normal axis; mutually exclusive with offset."
      },
      "bodies": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The world bodies to measure, hidden or not (default: the visible bodies the plane cuts)."
      },
      "offset": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Signed distance against the plane's normal, in design units or an expression."
      },
      "plane": {
        "$ref": "#/$defs/Plane",
        "description": "XY/XZ/YZ, construction name/id, or {origin?,normal}."
      }
    },
    "title": "SectionMeasureParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "SectionBody": {
        "description": "One body's section.",
        "properties": {
          "area_mm2": {
            "description": "The area of its regions, their holes taken away.",
            "format": "double",
            "type": "number"
          },
          "body": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "perimeter_mm": {
            "description": "The length of every loop of its regions, outer loops and holes.",
            "format": "double",
            "type": "number"
          },
          "region_count": {
            "description": "How many separate regions the section has.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "regions": {
            "items": {
              "$ref": "#/$defs/SectionRegion"
            },
            "type": "array"
          }
        },
        "required": [
          "body",
          "area_mm2",
          "perimeter_mm",
          "region_count",
          "regions"
        ],
        "type": "object"
      },
      "SectionRegion": {
        "description": "One separate region of a body's section.",
        "properties": {
          "area_mm2": {
            "description": "Its area, its holes taken away.",
            "format": "double",
            "type": "number"
          },
          "centroid": {
            "description": "Its centre of area, in the world (mm).",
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
          "holes": {
            "description": "How many holes it has.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "perimeter_mm": {
            "description": "The length of its outer loop and its holes.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "area_mm2",
          "perimeter_mm",
          "centroid",
          "holes"
        ],
        "type": "object"
      },
      "SectionUnmeasured": {
        "description": "A body `inspect.section.measure` could not measure.",
        "properties": {
          "body": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "reason": {
            "type": "string"
          }
        },
        "required": [
          "body",
          "reason"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `inspect.section.measure` returns.",
    "properties": {
      "area_mm2": {
        "description": "The area of the cut over every body measured.",
        "format": "double",
        "type": "number"
      },
      "bodies": {
        "description": "The bodies measured.",
        "items": {
          "$ref": "#/$defs/SectionBody"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "normal": {
        "description": "The plane's unit normal.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "origin": {
        "description": "A point on the plane.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "unmeasured": {
        "description": "The bodies left out of `area_mm2`, with why.",
        "items": {
          "$ref": "#/$defs/SectionUnmeasured"
        },
        "type": "array"
      }
    },
    "required": [
      "origin",
      "normal",
      "area_mm2",
      "bodies",
      "unmeasured"
    ],
    "title": "SectionMeasured",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
