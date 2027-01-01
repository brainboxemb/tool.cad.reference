{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.section.curves — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-inspect.section.curves.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.section.curves.md)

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
      "SectionCurvesPlane": {
        "additionalProperties": false,
        "description": "One cutting plane.",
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
            "description": "XY/XZ/YZ, a construction plane name or id, or {origin?, normal}, whose normal is three\nnumbers (an axis name is refused)."
          }
        },
        "required": [
          "plane"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "The exact cut of bodies by planes. Nothing is changed.",
    "properties": {
      "bodies": {
        "description": "The bodies to cut, by name (a mesh or open body is listed in `unmeasured`).",
        "items": {
          "type": "string"
        },
        "maxItems": 256,
        "minItems": 1,
        "type": "array"
      },
      "planes": {
        "description": "The planes to cut with, in the order the reply follows.",
        "items": {
          "$ref": "#/$defs/SectionCurvesPlane"
        },
        "maxItems": 256,
        "minItems": 1,
        "type": "array"
      },
      "sample_tolerance": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "Largest distance between a curved segment and its polyline, in design units or an expression\n(1e-6 to 10 mm, default 0.01 mm); never finer than a millionth of an arc's radius."
      }
    },
    "required": [
      "bodies",
      "planes"
    ],
    "title": "SectionCurvesParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "BodyCurves": {
        "description": "The cuts of one body, one per plane, in the order given.",
        "properties": {
          "body": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "planes": {
            "items": {
              "$ref": "#/$defs/PlaneCurves"
            },
            "type": "array"
          }
        },
        "required": [
          "body",
          "planes"
        ],
        "type": "object"
      },
      "CurvesUnmeasured": {
        "description": "A cut `inspect.section.curves` could not read.",
        "properties": {
          "body": {
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "plane": {
            "description": "The plane's index in the `planes` given, from 0.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "reason": {
            "type": "string"
          }
        },
        "required": [
          "body",
          "plane",
          "reason"
        ],
        "type": "object"
      },
      "PlaneCurves": {
        "description": "The cut by one plane.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "frame": {
            "$ref": "#/$defs/SectionFrame"
          },
          "regions": {
            "description": "Empty when the plane misses the body; null when the cut is in `unmeasured`.",
            "items": {
              "$ref": "#/$defs/SectionRegion"
            },
            "type": [
              "array",
              "null"
            ]
          }
        },
        "required": [
          "frame",
          "regions"
        ],
        "type": "object"
      },
      "SectionFrame": {
        "description": "Where the plane is, in the world (mm), after its offset.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "normal": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "origin": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "x_dir": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "y_dir": {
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
          "origin",
          "x_dir",
          "y_dir",
          "normal"
        ],
        "type": "object"
      },
      "SectionLoop": {
        "description": "A closed loop.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "segments": {
            "items": {
              "$ref": "#/$defs/SectionSegment"
            },
            "type": "array"
          },
          "signed_area": {
            "description": "Signed area in mm2: positive for an outer loop (counter-clockwise), negative for a hole.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "signed_area",
          "segments"
        ],
        "type": "object"
      },
      "SectionRegion": {
        "description": "An outer loop less its holes.",
        "properties": {
          "area": {
            "description": "The outer loop's area less the holes', in mm2.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "holes": {
            "items": {
              "$ref": "#/$defs/SectionLoop"
            },
            "type": "array"
          },
          "outer": {
            "$ref": "#/$defs/SectionLoop"
          }
        },
        "required": [
          "area",
          "outer",
          "holes"
        ],
        "type": "object"
      },
      "SectionSegment": {
        "description": "One exact boundary segment, with its sampled polyline.",
        "oneOf": [
          {
            "properties": {
              "a": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "b": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "polyline": {
                "items": {
                  "items": {
                    "format": "double",
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "type": "array"
              },
              "type": {
                "const": "line",
                "type": "string"
              }
            },
            "required": [
              "type",
              "a",
              "b",
              "polyline"
            ],
            "type": "object"
          },
          {
            "description": "Radians; `sweep` is signed, positive counter-clockwise, and `direction` says so.",
            "properties": {
              "center": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "direction": {
                "type": "string"
              },
              "end_angle": {
                "format": "double",
                "type": "number"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "polyline": {
                "items": {
                  "items": {
                    "format": "double",
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "type": "array"
              },
              "radius": {
                "format": "double",
                "type": "number"
              },
              "start_angle": {
                "format": "double",
                "type": "number"
              },
              "sweep": {
                "format": "double",
                "type": "number"
              },
              "type": {
                "const": "arc",
                "type": "string"
              }
            },
            "required": [
              "type",
              "center",
              "radius",
              "start_angle",
              "end_angle",
              "sweep",
              "direction",
              "polyline"
            ],
            "type": "object"
          },
          {
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "p0": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "p1": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "p2": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "p3": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "polyline": {
                "items": {
                  "items": {
                    "format": "double",
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "type": "array"
              },
              "type": {
                "const": "cubic",
                "type": "string"
              }
            },
            "required": [
              "type",
              "p0",
              "p1",
              "p2",
              "p3",
              "polyline"
            ],
            "type": "object"
          },
          {
            "description": "Rational quadratic Bezier of weight `w` at `apex`, weight 1 at both ends.",
            "properties": {
              "a": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "apex": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "b": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "polyline": {
                "items": {
                  "items": {
                    "format": "double",
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "type": "array"
              },
              "type": {
                "const": "conic",
                "type": "string"
              },
              "w": {
                "format": "double",
                "type": "number"
              }
            },
            "required": [
              "type",
              "a",
              "apex",
              "b",
              "w",
              "polyline"
            ],
            "type": "object"
          },
          {
            "description": "Bezier of degree `degree`, its `degree + 1` control points.",
            "properties": {
              "degree": {
                "format": "uint8",
                "maximum": 255,
                "minimum": 0,
                "type": "integer"
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "points": {
                "items": {
                  "items": {
                    "format": "double",
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "type": "array"
              },
              "polyline": {
                "items": {
                  "items": {
                    "format": "double",
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "type": "array"
              },
              "type": {
                "const": "bezier",
                "type": "string"
              }
            },
            "required": [
              "type",
              "degree",
              "points",
              "polyline"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "bodies": {
        "description": "One entry per body, in the order given.",
        "items": {
          "$ref": "#/$defs/BodyCurves"
        },
        "type": "array"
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
      },
      "sample_tolerance": {
        "description": "The sampling tolerance used, in mm.",
        "format": "double",
        "type": "number"
      },
      "unmeasured": {
        "description": "The cuts that could not be read, with why.",
        "items": {
          "$ref": "#/$defs/CurvesUnmeasured"
        },
        "type": "array"
      }
    },
    "required": [
      "bodies",
      "unmeasured",
      "sample_tolerance"
    ],
    "title": "SectionCurvesResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
