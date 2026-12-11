{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.dimension_tolerance — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.dimension_tolerance.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/sketch.dimension_tolerance.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "FitToleranceParam": {
        "additionalProperties": false,
        "description": "An ISO 286 fit code, e.g. `\"H7\"`.",
        "properties": {
          "fit": {
            "type": "string"
          }
        },
        "required": [
          "fit"
        ],
        "type": "object"
      },
      "LimitsToleranceParam": {
        "additionalProperties": false,
        "description": "Absolute upper and lower limits, in the drawing's units (degrees for an angle).",
        "properties": {
          "lower": {
            "format": "double",
            "type": "number"
          },
          "upper": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "upper",
          "lower"
        ],
        "type": "object"
      },
      "PlusMinusToleranceParam": {
        "additionalProperties": false,
        "description": "Symmetric or asymmetric deviations from the nominal, in the drawing's units (degrees for an angle).",
        "properties": {
          "minus": {
            "description": "Lower deviation below nominal (`-minus`, e.g. `0.1` for `±0.1`).",
            "format": "double",
            "type": "number"
          },
          "plus": {
            "description": "Upper deviation above nominal (`+plus`).",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "plus",
          "minus"
        ],
        "type": "object"
      },
      "RoleParam": {
        "description": "A dimension's role.",
        "enum": [
          "normal",
          "auxiliary",
          "exact"
        ],
        "type": "string"
      },
      "SketchTarget": {
        "anyOf": [
          {
            "minimum": 0,
            "type": "integer"
          },
          {
            "type": "string"
          }
        ],
        "description": "The sketch: its feature id or its name (default: the one being edited)."
      },
      "ToleranceParam": {
        "anyOf": [
          {
            "$ref": "#/$defs/PlusMinusToleranceParam"
          },
          {
            "$ref": "#/$defs/LimitsToleranceParam"
          },
          {
            "$ref": "#/$defs/FitToleranceParam"
          }
        ],
        "description": "Tolerance or fit code on a single drawing dimension: `{plus, minus}` deviations,\n`{upper, lower}` limits, or `{fit: \"H7\"}`."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Set, change or clear a sketch dimension's tolerance, its role and its count (RFC 0025), without\ntyping its value again. One undo step.",
    "properties": {
      "count": {
        "default": null,
        "description": "How many like features it measures (`4×`), 2 to 10000, or null for one. Left out: unchanged.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "dimension": {
        "description": "The dimension: its constraint id or its parameter name.",
        "type": "string"
      },
      "role": {
        "anyOf": [
          {
            "$ref": "#/$defs/RoleParam"
          },
          {
            "type": "null"
          }
        ],
        "default": null,
        "description": "`normal`, `auxiliary` (shown in parentheses) or `exact` (basic, in a box); an auxiliary or\nexact dimension takes no tolerance. Left out: unchanged."
      },
      "sketch": {
        "$ref": "#/$defs/SketchTarget",
        "description": "The sketch (default: the one being edited)."
      },
      "tolerance": {
        "anyOf": [
          {
            "$ref": "#/$defs/ToleranceParam"
          },
          {
            "type": "null"
          }
        ],
        "description": "`{plus, minus}` deviations or `{upper, lower}` limits in the design's units (degrees for an\nangle), `{fit: \"H7\"}`, or null to take the tolerance away. Left out: unchanged."
      }
    },
    "required": [
      "dimension"
    ],
    "title": "DimensionToleranceParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "RoleParam": {
        "description": "A dimension's role.",
        "enum": [
          "normal",
          "auxiliary",
          "exact"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `sketch.dimension_tolerance` returns.",
    "properties": {
      "changed": {
        "description": "Whether anything changed.",
        "type": "boolean"
      },
      "count": {
        "description": "How many like features it measures; null for one.",
        "format": "uint32",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "created": {
        "description": "What the command added to its sketch: the ids the sketch has now and did not before.",
        "properties": {
          "constraints": {
            "description": "Constraint ids, dimensions not among them.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "curves": {
            "description": "Curve ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "dimensions": {
            "description": "Dimension ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "points": {
            "description": "Point ids.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "wires": {
            "description": "The ids of 3D curves, when the command made any.",
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "required": [
          "points",
          "curves",
          "constraints",
          "dimensions"
        ],
        "type": "object"
      },
      "dimension": {
        "description": "The dimension's constraint id.",
        "type": "string"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "role": {
        "$ref": "#/$defs/RoleParam",
        "description": "`normal`, `auxiliary` or `exact`."
      },
      "tolerance": {
        "description": "The tolerance as saved: deviations and limits in mm, or radians for an angle; null for none."
      }
    },
    "required": [
      "dimension",
      "tolerance",
      "role",
      "count",
      "changed"
    ],
    "title": "DimensionToleranceResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
