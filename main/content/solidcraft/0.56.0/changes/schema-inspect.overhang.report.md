{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "inspect.overhang.report — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-inspect.overhang.report.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.overhang.report.md)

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
        "description": "Additional angle a region may reach above the limit before being measured. Default 0.",
        "format": "double",
        "maximum": 90.0,
        "minimum": 0.0,
        "type": [
          "number",
          "null"
        ]
      },
      "body": {
        "description": "Placed body name. Omit to measure all visible bodies together on one build plate.",
        "type": [
          "string",
          "null"
        ]
      },
      "direction": {
        "$ref": "#/$defs/AxisDir",
        "description": "Build axis or nonzero build direction. Default +Z."
      }
    },
    "title": "OverhangReportParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "OverhangFace": {
        "properties": {
          "area_mm2": {
            "description": "Area of this face past the angle limit, in mm².",
            "format": "double",
            "type": "number"
          },
          "body": {
            "description": "The placed body name.",
            "type": "string"
          },
          "face": {
            "description": "Zero-based B-rep face index of this revision, as in `model.faces`.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "lowest_point_mm": {
            "description": "Estimated lowest point along the build direction, in world mm.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "steepest_angle_deg": {
            "description": "The steepest angle measured on this overhang in degrees from vertical.",
            "format": "double",
            "type": "number"
          },
          "steepest_point_mm": {
            "description": "Estimated point of the steepest overhang, in world mm.",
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
          "body",
          "face",
          "area_mm2",
          "steepest_angle_deg",
          "steepest_point_mm",
          "lowest_point_mm"
        ],
        "type": "object"
      },
      "UncheckedOverhang": {
        "properties": {
          "body": {
            "type": "string"
          },
          "face": {
            "description": "The face index, or null if the whole body could not be measured.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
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
          "face",
          "reason"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The overhanging regions of the measured bodies, estimated from their trimmed B-rep faces.",
    "properties": {
      "angle_deg": {
        "format": "double",
        "type": "number"
      },
      "angle_tolerance_deg": {
        "format": "double",
        "type": "number"
      },
      "complete": {
        "description": "Whether all requested geometry was checked.",
        "type": "boolean"
      },
      "direction": {
        "description": "The unit build direction in world coordinates.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "effective_angle_deg": {
        "description": "The limit plus the tolerance, capped at 90°. A face exactly at this angle passes.",
        "format": "double",
        "type": "number"
      },
      "face_count": {
        "description": "Number of measured faces with a positive overhanging area.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "faces": {
        "items": {
          "$ref": "#/$defs/OverhangFace"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "lowest_point_mm": {
        "description": "Estimated lowest point along the build direction, in world mm.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": [
          "array",
          "null"
        ]
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "plate_level_mm": {
        "description": "The lowest body point projected along the build direction from the world origin.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "steepest_angle_deg": {
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "steepest_point_mm": {
        "description": "Estimated point of the steepest overhang, in world mm.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": [
          "array",
          "null"
        ]
      },
      "total_area_mm2": {
        "description": "Sum of the measured face areas. When incomplete, it describes only the measured faces.",
        "format": "double",
        "type": "number"
      },
      "unchecked": {
        "description": "Bodies or faces that could not be measured, with the reason.",
        "items": {
          "$ref": "#/$defs/UncheckedOverhang"
        },
        "type": "array"
      }
    },
    "required": [
      "direction",
      "angle_deg",
      "angle_tolerance_deg",
      "effective_angle_deg",
      "plate_level_mm",
      "total_area_mm2",
      "face_count",
      "steepest_angle_deg",
      "steepest_point_mm",
      "lowest_point_mm",
      "faces",
      "unchecked",
      "complete"
    ],
    "title": "OverhangReport",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
