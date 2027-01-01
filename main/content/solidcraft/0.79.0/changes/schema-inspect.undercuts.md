{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.undercuts — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-inspect.undercuts.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.undercuts.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
    "description": "`inspect.undercuts`: which areas of a body can't come free along a pull direction.",
    "properties": {
      "body": {
        "default": null,
        "description": "The body to check (default: the only visible solid body).",
        "type": [
          "string",
          "null"
        ]
      },
      "max_steps": {
        "default": null,
        "description": "The most steps the check may take; the faces it doesn't reach are listed under\n`unchecked`. It doesn't bound the whole time: the faces' own areas and boxes are read\nfirst and are not counted.",
        "format": "uint64",
        "minimum": 1,
        "type": [
          "integer",
          "null"
        ]
      },
      "pull": {
        "anyOf": [
          {
            "$ref": "#/$defs/Direction3"
          },
          {
            "type": "null"
          }
        ],
        "description": "The pull direction, not zero (default `[0, 0, 1]`). The part is pulled both ways along\nit. Give all its digits: a wall more than 0.000001 radians off it is no longer upright."
      }
    },
    "title": "UndercutsParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "UncheckedFace": {
        "description": "A face, or part of one, that could not be judged.",
        "properties": {
          "area_mm2": {
            "description": "The area not judged in mm², `null` when the face's area isn't known.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "face": {
            "description": "The face's index, as in `model.faces`.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "reason": {
            "$ref": "#/$defs/UncheckedReason",
            "description": "Why."
          }
        },
        "required": [
          "face",
          "area_mm2",
          "reason"
        ],
        "type": "object"
      },
      "UncheckedReason": {
        "description": "Why a face, or part of one, could not be judged.",
        "oneOf": [
          {
            "const": "curved_face",
            "description": "It is neither flat nor a round cylinder. One in a hollow without a way out is listed\nunder `sealed` instead.",
            "type": "string"
          },
          {
            "const": "unreadable",
            "description": "The face or one of its edges can't be read, or its outline has a gap.",
            "type": "string"
          },
          {
            "const": "not_covered",
            "description": "Its outline doesn't match its surface or its area.",
            "type": "string"
          },
          {
            "const": "behind_unchecked",
            "description": "A face that is itself unchecked may block it.",
            "type": "string"
          },
          {
            "const": "work_limit",
            "description": "The limit on the work ran out first.",
            "type": "string"
          }
        ]
      },
      "UndercutAreas": {
        "description": "The areas of the whole body in mm², by group. A face whose area isn't known is in none.",
        "properties": {
          "approximate": {
            "description": "Whether any of these areas is approximate.",
            "type": "boolean"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "possible_undercut": {
            "description": "An undercut no larger than the method's own error: it may be real or not.",
            "format": "double",
            "type": "number"
          },
          "sealed": {
            "description": "Lies in a hollow without a way out.",
            "format": "double",
            "type": "number"
          },
          "side_a": {
            "description": "Comes free along the pull.",
            "format": "double",
            "type": "number"
          },
          "side_b": {
            "description": "Comes free against the pull.",
            "format": "double",
            "type": "number"
          },
          "straight": {
            "description": "Runs along the pull and comes free at least one way.",
            "format": "double",
            "type": "number"
          },
          "unchecked": {
            "description": "Not known.",
            "format": "double",
            "type": "number"
          },
          "undercut": {
            "description": "Can't come free.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "side_a",
          "side_b",
          "straight",
          "undercut",
          "possible_undercut",
          "sealed",
          "unchecked",
          "approximate"
        ],
        "type": "object"
      },
      "UndercutFace": {
        "description": "A face with an area that can't come free, or may not.",
        "properties": {
          "approximate": {
            "description": "Whether the face's areas are approximate.",
            "type": "boolean"
          },
          "area_mm2": {
            "description": "The area that can't come free, in mm².",
            "format": "double",
            "type": "number"
          },
          "at": {
            "description": "A point of that area, which can be used as a face pick.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "blocked_by": {
            "description": "The faces found above or below it, by index. A face may block itself.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "error_estimate_mm2": {
            "description": "An estimate, not a bound, of how far off `area_mm2` is, in mm²: 0 when it is exact,\n`null` when it could not be worked out.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "face": {
            "description": "The face's index, as in `model.faces`.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "face_area_mm2": {
            "description": "The whole face's area in mm².",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          }
        },
        "required": [
          "face",
          "area_mm2",
          "face_area_mm2",
          "at",
          "blocked_by",
          "approximate",
          "error_estimate_mm2"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "`inspect.undercuts`'s reply.",
    "properties": {
      "areas_mm2": {
        "$ref": "#/$defs/UndercutAreas",
        "description": "The areas by group."
      },
      "body": {
        "description": "The body checked.",
        "type": "string"
      },
      "clear": {
        "description": "The verdict: `complete`, and nothing undercut, possibly undercut or sealed.",
        "type": "boolean"
      },
      "complete": {
        "description": "Every face was judged and the limit was not reached.",
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "free_tolerance_mm": {
        "description": "\"Free\" means free down to this size, in mm. It is 0.004, and more where a tall wall\nleans a little off the pull. Beside a sharp inner corner or a round face a wider strip\nof a wall can be missed.",
        "format": "double",
        "type": "number"
      },
      "limit_reached": {
        "description": "The limit on the work ran out. `unchecked` may still be empty, when only the work on the\nerrors was left: read `complete`.",
        "type": "boolean"
      },
      "possible_undercuts": {
        "description": "The faces to look at: the area found may be a real undercut or the method's own error.",
        "items": {
          "$ref": "#/$defs/UndercutFace"
        },
        "type": "array"
      },
      "pull": {
        "description": "The pull, as a unit direction.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "sealed": {
        "description": "The faces of hollows without a way out, by index, curved ones too.",
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "steps": {
        "description": "The steps the check took.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "unchecked": {
        "description": "The faces, or parts of faces, that could not be judged.",
        "items": {
          "$ref": "#/$defs/UncheckedFace"
        },
        "type": "array"
      },
      "undercuts": {
        "description": "The faces with an area that can't come free.",
        "items": {
          "$ref": "#/$defs/UndercutFace"
        },
        "type": "array"
      }
    },
    "required": [
      "body",
      "pull",
      "areas_mm2",
      "undercuts",
      "possible_undercuts",
      "sealed",
      "unchecked",
      "free_tolerance_mm",
      "steps",
      "limit_reached",
      "complete",
      "clear"
    ],
    "title": "Undercuts",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
