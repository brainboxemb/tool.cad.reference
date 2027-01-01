{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.zone.save_check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-annotation.zone.save_check.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/annotation.zone.save_check.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "OccurrencePath": {
        "description": "An exact placement path: 1 to 64 occurrence ids from the root down.",
        "items": {
          "maximum": 18446744073709551615,
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 64,
        "minItems": 1,
        "type": "array"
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
    "description": "What `annotation.zone.check` takes.",
    "properties": {
      "applied_filters": {
        "default": [],
        "description": "Which filters were applied before supplying these points. The checker applies none.",
        "items": {
          "additionalProperties": false,
          "properties": {
            "kind": {
              "enum": [
                "gaussian"
              ],
              "type": "string"
            },
            "owner": {
              "enum": [
                "feature",
                "tolerance"
              ],
              "type": "string"
            },
            "parameters": {
              "description": "Cut-off length first. Keep subsequent length and count parameters in order.",
              "items": {
                "additionalProperties": false,
                "maxProperties": 1,
                "minProperties": 1,
                "properties": {
                  "count": {
                    "maximum": 4294967295,
                    "minimum": 1,
                    "type": "integer"
                  },
                  "mm": {
                    "exclusiveMinimum": 0,
                    "type": "number"
                  },
                  "um": {
                    "exclusiveMinimum": 0,
                    "type": "number"
                  }
                },
                "type": "object"
              },
              "maxItems": 8,
              "minItems": 1,
              "type": "array"
            }
          },
          "required": [
            "kind",
            "owner",
            "parameters"
          ],
          "type": "object"
        },
        "maxItems": 2,
        "type": "array"
      },
      "frame": {
        "description": "The feature control frame.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "occurrence": {
        "anyOf": [
          {
            "$ref": "#/$defs/OccurrencePath"
          },
          {
            "type": "null"
          }
        ],
        "description": "One placement of the frame's component: the points were measured on that part. Default:\nwhere the frame's face stands."
      },
      "point_uncertainty_mm": {
        "default": null,
        "description": "How far a measured point can be from the place on the surface it stands for, any way, in mm:\n0 to 1000. The width can then be wrong by twice that. Default: the points count as exact.",
        "format": "double",
        "maximum": 1000.0,
        "minimum": 0.0,
        "type": [
          "number",
          "null"
        ]
      },
      "points": {
        "description": "The points measured on the frame's face, in mm in the design's frame, already aligned to the\npart's datums as the model has them. At most 100000, each coordinate from -1000000 to\n1000000.",
        "items": {
          "allOf": [
            {
              "$ref": "#/$defs/Point3"
            },
            {
              "items": {
                "maximum": 1000000.0,
                "minimum": -1000000.0
              },
              "properties": {
                "x": {
                  "maximum": 1000000.0,
                  "minimum": -1000000.0
                },
                "y": {
                  "maximum": 1000000.0,
                  "minimum": -1000000.0
                },
                "z": {
                  "maximum": 1000000.0,
                  "minimum": -1000000.0
                }
              }
            }
          ]
        },
        "maxItems": 100000,
        "type": "array"
      }
    },
    "required": [
      "frame",
      "points"
    ],
    "title": "ZoneCheckParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FoundPlane": {
        "description": "The middle plane of the zone found for the points.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "normal": {
            "description": "Its unit normal, out of the material.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "point": {
            "description": "Its point nearest the middle of the face, in mm.",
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
          "point",
          "normal"
        ],
        "type": "object"
      },
      "ZoneCoverage": {
        "description": "Which parts of the face have a measured point. The box around the face, in its own plane, is cut\ninto 3 by 3 equal parts, and those the face reaches by more than a hundredth of a part count.",
        "properties": {
          "empty": {
            "description": "For each part without one, a place on the face in it, in mm in the design's frame.",
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "measured": {
            "description": "How many of these have a point.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "parts": {
            "description": "How many of the parts the face reaches, up to 9.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "parts",
          "measured",
          "empty"
        ],
        "type": "object"
      },
      "ZoneFreedom": {
        "description": "One thing of a zone the datums hold or leave free.",
        "oneOf": [
          {
            "const": "direction",
            "description": "Which way the zone faces, altogether.",
            "type": "string"
          },
          {
            "const": "angle",
            "description": "Only the zone's angle to the datum: it can still `turn` about the datum's normal.",
            "type": "string"
          },
          {
            "const": "turn",
            "description": "The turn about the datum's normal.",
            "type": "string"
          },
          {
            "const": "position",
            "description": "Where the zone lies along its normal.",
            "type": "string"
          }
        ]
      },
      "ZonePoint": {
        "description": "A measured point and its place in the zone found.",
        "properties": {
          "deviation_mm": {
            "description": "How far it is from the middle plane, in mm: above zero out of the material, below zero into\nit. None is more than half of `width_mm` either way.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "index": {
            "description": "Its place in the list given, from 0.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "point": {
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
          "index",
          "point",
          "deviation_mm"
        ],
        "type": "object"
      },
      "ZoneVerdict": {
        "description": "Whether the points lie within the tolerance.",
        "oneOf": [
          {
            "const": "fits",
            "description": "They do. The limit itself counts as within.",
            "type": "string"
          },
          {
            "const": "does_not_fit",
            "description": "No zone of the tolerance's width that the datums allow has every point in it.",
            "type": "string"
          },
          {
            "const": "undecided",
            "description": "It can't be told: `reason` and `why` say what is missing.",
            "type": "string"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `annotation.zone.check` returns. It judges the points given: what lies between them isn't\nknown.",
    "properties": {
      "coverage": {
        "anyOf": [
          {
            "$ref": "#/$defs/ZoneCoverage"
          },
          {
            "type": "null"
          }
        ]
      },
      "datums": {
        "description": "The datums the frame names, by letters, primary first.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "frame": {
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "free": {
        "items": {
          "$ref": "#/$defs/ZoneFreedom"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "held": {
        "description": "What the datums hold of the zone, as `annotation.zone` says. The zone was turned and moved\nonly by what they leave `free`.",
        "items": {
          "$ref": "#/$defs/ZoneFreedom"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "middle": {
        "anyOf": [
          {
            "$ref": "#/$defs/FoundPlane"
          },
          {
            "type": "null"
          }
        ],
        "description": "The middle plane of that zone, in the design's frame."
      },
      "point_uncertainty_mm": {
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "points": {
        "description": "How many points were given.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "reason": {
        "description": "Why the verdict is `undecided`. A status of `annotation.zone` when there is no zone to check\nagainst, `unmeasurable` too for a point that can't be measured to the face; else\n`filter_mismatch`, `too_few_points`, `off_the_face`, `not_along_the_face`, `missing_sector`, `uncertainty` (the\npoints' uncertainty covers the limit) or `not_settled` (the tolerance is between the two\nbounds the search for the least width stopped at, or closer to the width than the points'\ncoordinates have digits for).",
        "type": [
          "string",
          "null"
        ]
      },
      "tolerance_mm": {
        "description": "The width the frame allows, in mm.",
        "format": "double",
        "type": "number"
      },
      "verdict": {
        "$ref": "#/$defs/ZoneVerdict"
      },
      "why": {
        "description": "The same in words.",
        "type": [
          "string",
          "null"
        ]
      },
      "width_at_least_mm": {
        "description": "Only when the search stopped at its limit: the least width is no less than this, in mm, and\nno more than `width_mm`.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "width_mm": {
        "description": "The least width of a zone, held by the datums as above, that has every point in it, in mm.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "worst": {
        "description": "The points farthest from the middle plane, up to 10, the farthest first.",
        "items": {
          "$ref": "#/$defs/ZonePoint"
        },
        "type": "array"
      }
    },
    "required": [
      "frame",
      "verdict",
      "datums",
      "tolerance_mm",
      "points",
      "worst"
    ],
    "title": "ZoneCheckResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
