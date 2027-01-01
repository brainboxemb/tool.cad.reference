{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.value_at — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-inspect.value_at.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.value_at.md)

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
      "SurfaceValue": {
        "description": "A value `inspect.value_at` reads.",
        "enum": [
          "draft",
          "curvature",
          "thickness",
          "overhang"
        ],
        "type": "string"
      },
      "ThicknessMethod": {
        "description": "How Thickness Analysis measures wall thickness behind each face point.",
        "oneOf": [
          {
            "const": "ray",
            "description": "Ray along the face's inward normal to the opposite face (default).",
            "type": "string"
          },
          {
            "const": "ball",
            "description": "Diameter of the largest inscribed sphere touching the face at the point (shrinking ball).",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Read selected measurements on a body's surface at one point.",
    "properties": {
      "angle": {
        "description": "Overhang limit from vertical in degrees. Defaults to the active limit, otherwise 45.",
        "format": "double",
        "maximum": 90.0,
        "minimum": 0.0,
        "type": [
          "number",
          "null"
        ]
      },
      "angle_tolerance_deg": {
        "description": "Extra degrees allowed above the limit. Defaults to the active allowance, otherwise 0.",
        "format": "double",
        "maximum": 90.0,
        "minimum": 0.0,
        "type": [
          "number",
          "null"
        ]
      },
      "at": {
        "$ref": "#/$defs/Point3",
        "description": "A world-space point on the body, in mm. It may lie on the display mesh: it is moved to the\nnearest point of the exact faces first. A point farther from them than 1 mm, or than the\ncoarsest display mesh of a large body (0.3 % of its size), is refused."
      },
      "body": {
        "description": "The body's name (1–512 UTF-8 bytes), including a placed copy's name for an occurrence.",
        "maxLength": 512,
        "minLength": 1,
        "type": "string"
      },
      "direction": {
        "$ref": "#/$defs/AxisDir",
        "description": "Build direction for overhang. Defaults to the active Overhang direction, otherwise +Z."
      },
      "edge_margin": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Exclude points this close to sharp convex edges, in design units or as a length expression.\nFrom 0 to less than 1e6 mm. Defaults to the active Thickness margin, otherwise 0."
      },
      "method": {
        "anyOf": [
          {
            "$ref": "#/$defs/ThicknessMethod"
          },
          {
            "type": "null"
          }
        ],
        "description": "Wall measurement method. Defaults to the active Thickness method, otherwise ray."
      },
      "pull": {
        "anyOf": [
          {
            "$ref": "#/$defs/AxisDir"
          },
          {
            "type": "null"
          }
        ],
        "description": "The pull direction `draft` is measured to. Default +Z."
      },
      "values": {
        "description": "The values to read, at least one.",
        "items": {
          "$ref": "#/$defs/SurfaceValue"
        },
        "minItems": 1,
        "type": "array"
      }
    },
    "required": [
      "body",
      "at",
      "values"
    ],
    "title": "ValueAtParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "SurfaceCurvature": {
        "description": "The principal curvatures of a face at a point: positive where it bends round the material (a\nshaft), negative where it bends round the space outside (a bore).",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "max_per_mm": {
            "description": "The larger of the two, in 1/mm.",
            "format": "double",
            "type": "number"
          },
          "min_per_mm": {
            "description": "The smaller of the two, in 1/mm.",
            "format": "double",
            "type": "number"
          },
          "min_radius_mm": {
            "description": "The radius of the tighter bend, whichever way it goes. Null where the face is flat.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "required": [
          "max_per_mm",
          "min_per_mm",
          "min_radius_mm"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The exact values at one point of a body's surface.",
    "properties": {
      "at": {
        "description": "The point of the exact face the values are read at, in world-space mm.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "body": {
        "description": "The body's world-space name.",
        "type": "string"
      },
      "curvature": {
        "anyOf": [
          {
            "$ref": "#/$defs/SurfaceCurvature"
          },
          {
            "type": "null"
          }
        ],
        "description": "Left out when not asked for, and where the face has no curvature (`note` says so)."
      },
      "draft_deg": {
        "description": "90° less the angle between the normal and the pull direction, as Draft Analysis shades it:\npositive where the face looks along the pull, negative where it looks against it. Left out\nwhen not asked for, and where the face has no normal (`note` says so).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "exact": {
        "description": "Whether the values are the exact face's. Always true: a mesh body is refused.",
        "type": "boolean"
      },
      "face": {
        "description": "The face's index in model.faces. On an edge or a corner, one of the faces that meet there.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "normal": {
        "description": "Outward unit normal in world coordinates, away from material (on a surface body, to the\nside the face looks to). Null where the face has none, such as the tip of a cone.",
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
      "note": {
        "description": "Why a value asked for is left out.",
        "type": [
          "string",
          "null"
        ]
      },
      "on_build_plate": {
        "description": "Contact with the build plate defined by the visible scene along the build direction.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "overhang": {
        "description": "Whether this point is beyond the effective overhang limit and off the build plate.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "overhang_deg": {
        "description": "Signed angle from vertical in degrees. A downward face reads +90, an upward one −90.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "thickness_mm": {
        "description": "Wall thickness in mm. Zero is a measurement. Omitted if unavailable or not requested.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "body",
      "face",
      "at",
      "normal",
      "exact"
    ],
    "title": "ValueAtResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
