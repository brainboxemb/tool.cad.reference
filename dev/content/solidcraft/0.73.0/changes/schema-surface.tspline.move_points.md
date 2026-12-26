{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.move_points — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.tspline.move_points.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.move_points.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
      },
      "Move3": {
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
        "description": "A move in mm, how far along X, Y and Z: [x, y, z] or {\"x\", \"y\", \"z\"}."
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
    "description": "Move control points of a T-spline Surface.",
    "properties": {
      "by": {
        "anyOf": [
          {
            "$ref": "#/$defs/Move3"
          },
          {
            "type": "null"
          }
        ],
        "description": "The move for every picked point, `[dx, dy, dz]` in mm (give this or `to`)."
      },
      "feature": {
        "$ref": "#/$defs/IdOrName",
        "description": "The T-spline Surface feature, by id or name."
      },
      "points": {
        "description": "The control points to move, each picked by a world point: the control point nearest it.",
        "items": {
          "$ref": "#/$defs/Point3"
        },
        "maxItems": 16384,
        "minItems": 1,
        "type": "array"
      },
      "to": {
        "description": "Where each picked point goes, one world point per pick, in mm (give this or `by`).",
        "items": {
          "$ref": "#/$defs/Point3"
        },
        "maxItems": 16384,
        "minItems": 1,
        "type": [
          "array",
          "null"
        ]
      }
    },
    "required": [
      "feature",
      "points"
    ],
    "title": "MovePointsParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "TsplineClosedLine": {
        "description": "A grid line added to close the cage to analysis-suitability.",
        "properties": {
          "along": {
            "description": "The parameter it runs along: `s` for a line of constant t (a row), `t` for a column.",
            "type": "string"
          },
          "at": {
            "description": "The value of the other parameter on it.",
            "format": "double",
            "type": "number"
          },
          "chart": {
            "description": "The chart it is in.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "range": {
            "description": "Where it runs, `[from, to]` along it.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "chart",
          "along",
          "at",
          "range"
        ],
        "type": "object"
      },
      "TsplineSheetSide": {
        "description": "A side of the sheet as attach names it and saves it: a run of chart sides between two corners\nof the sheet, by its lowest chart and that chart's side.",
        "properties": {
          "chart": {
            "description": "The run's lowest chart: 0 on a cage of one chart.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "side": {
            "description": "Its side there: s0, s1, t0 or t1.",
            "type": "string"
          }
        },
        "required": [
          "chart",
          "side"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What a T-spline edit did.",
    "properties": {
      "closed": {
        "description": "The grid lines added to close the cage to analysis-suitability before an attached side's\nrule refined it: their points sit by the split rule, so the sheet moved slightly there.\nLeft out when none was added.",
        "items": {
          "$ref": "#/$defs/TsplineClosedLine"
        },
        "type": "array"
      },
      "edited": {
        "description": "The edited feature's name.",
        "type": "string"
      },
      "feature": {
        "description": "The edited feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "lines": {
        "description": "The grid lines it has now along s and t (chart 0's, when the cage has several charts).",
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "points": {
        "description": "The control points the surface has now.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "refitted": {
        "description": "After a change of how a fill or a replacement meets its edges: how many of the control\npoints you had shaped no longer stand where they did, now set by the edges or by a grid line\nthe new order added beside them. Left out for other edits.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "round_star": {
        "description": "The star points whose rings a split split, because a square it was asked for lay in them, or\nthe closure split first, because a line it carried would have crossed them: once per ring\nsplit, as indices into the net's `points` after the edit. Left out when none was.",
        "items": {
          "format": "uint",
          "minimum": 0,
          "type": "integer"
        },
        "type": "array"
      },
      "side": {
        "anyOf": [
          {
            "$ref": "#/$defs/TsplineSheetSide"
          },
          {
            "type": "null"
          }
        ],
        "description": "The side attach, detach or continue named, as it is saved: the side of the sheet, by its\nrun's lowest chart (the seam's own name). Left out for other edits."
      }
    },
    "required": [
      "feature",
      "edited",
      "points",
      "lines"
    ],
    "title": "TsplineEdited",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
