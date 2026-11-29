{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "surface.midsurface_analyze — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-surface.midsurface_analyze.html"
}

**Added** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.midsurface_analyze.md)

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
    "description": "Propose the mid-surface pairs of a thin-walled solid, without changing the design: each pair\nof faces that face each other across material, with its thickness, area, aspect, confidence\nand notes; every other face with the reason it is in no pair (a rim of a wall is accounted\nfor); the wall thicknesses found, with a limit suggested for each; and what building the\nconfident pairs would leave out.",
    "properties": {
      "body": {
        "description": "The solid, by name.",
        "type": "string"
      },
      "max_thickness": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The thickest wall to pair across. Default: the suggestion from a first look at the body."
      },
      "min_aspect": {
        "default": null,
        "description": "Walls whose span is less than this many times their thickness need a decision. Default: 5.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "min_thickness": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The thinnest wall to pair across. Default: 0."
      }
    },
    "required": [
      "body"
    ],
    "title": "MidsurfaceAnalyzeParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "MidsurfaceCluster": {
        "description": "A wall thickness found among the confident pairs.",
        "properties": {
          "area": {
            "description": "The pairs' total area, mm².",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "pairs": {
            "description": "How many pairs.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "suggested_limit": {
            "description": "A `max_thickness` that takes this wall thickness and thinner ones, and no thicker one.",
            "format": "double",
            "type": "number"
          },
          "thickness": {
            "description": "The thickness, mm (the thinnest in the cluster).",
            "format": "double",
            "type": "number"
          },
          "up_to": {
            "description": "The thickest in the cluster, mm.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "thickness",
          "up_to",
          "area",
          "pairs",
          "suggested_limit"
        ],
        "type": "object"
      },
      "MidsurfaceCompleteness": {
        "description": "Where each face goes when the confident pairs are built.",
        "properties": {
          "faces": {
            "description": "How many faces the body has.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "paired": {
            "description": "Faces in the confident pairs.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "rims": {
            "description": "Faces that are the thin ends of those walls.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "uncovered": {
            "description": "Every other face, with its reason: nothing is left out silently.",
            "items": {
              "$ref": "#/$defs/MidsurfaceUncovered"
            },
            "type": "array"
          }
        },
        "required": [
          "faces",
          "paired",
          "rims",
          "uncovered"
        ],
        "type": "object"
      },
      "MidsurfaceLeftover": {
        "description": "A face in no pair.",
        "properties": {
          "face": {
            "description": "The face's index in the body.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "gap": {
            "description": "For `out_of_range`, `too_thin` and `no_overlap`: how far away the facing face is, mm.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "pairs": {
            "description": "For `rim`: the pairs (indices into `pairs`) whose walls hold it.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "reason": {
            "description": "`rim` (the thin end of a paired wall: accounted for), `not_plane_or_cylinder`,\n`out_of_range` (a face looks back, `gap` mm away, past `max_thickness`), `too_thin` (a face\nlooks back nearer than `min_thickness`), `no_overlap` (a face looks back within the limits\nbut the two do not overlap), or `no_facing_face`.",
            "type": "string"
          }
        },
        "required": [
          "face",
          "reason"
        ],
        "type": "object"
      },
      "MidsurfacePair": {
        "description": "One proposed pair of faces.",
        "properties": {
          "area": {
            "description": "The sheet's area before its joints are made, mm².",
            "format": "double",
            "type": "number"
          },
          "aspect": {
            "description": "The square root of the area over the thickness: below `min_aspect`, not shell-like.",
            "format": "double",
            "type": "number"
          },
          "confidence": {
            "description": "`high` (built by default) or `review` (needs a decision: see `notes`).",
            "type": "string"
          },
          "coverage": {
            "description": "The share of the smaller face the other covers, 0 to 1.",
            "format": "double",
            "type": "number"
          },
          "faces": {
            "description": "The two faces' indices in the body.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "filled_over": {
            "description": "Openings that do not go straight through (in one face only, a boss's foot or a pocket; or\nclosed or narrowing between the faces, a counterbored bore) the sheet is filled over, mm².",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "notes": {
            "description": "Why the pair needs a decision, in words.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "points": {
            "description": "A point inside each face: what `pairs` takes to build this pair.",
            "items": {
              "items": {
                "format": "double",
                "type": "number"
              },
              "maxItems": 3,
              "minItems": 3,
              "type": "array"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "round": {
            "description": "Whether the wall is round (two coaxial cylinders).",
            "type": "boolean"
          },
          "thickness": {
            "description": "The wall's thickness, mm.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "faces",
          "points",
          "thickness",
          "area",
          "coverage",
          "aspect",
          "confidence",
          "round",
          "filled_over",
          "notes"
        ],
        "type": "object"
      },
      "MidsurfaceUncovered": {
        "description": "A face that building the confident pairs leaves uncovered.",
        "properties": {
          "face": {
            "description": "The face's index in the body.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "why": {
            "description": "Why, in words.",
            "type": "string"
          }
        },
        "required": [
          "face",
          "why"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `surface.midsurface_analyze` returns.",
    "properties": {
      "body": {
        "description": "The body analysed.",
        "type": "string"
      },
      "clusters": {
        "description": "The wall thicknesses found, thinnest first.",
        "items": {
          "$ref": "#/$defs/MidsurfaceCluster"
        },
        "type": "array"
      },
      "completeness": {
        "$ref": "#/$defs/MidsurfaceCompleteness",
        "description": "What building the confident pairs would cover."
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "leftovers": {
        "description": "The faces in no pair, each with its reason; rims (the thin ends of paired walls) among\nthem are accounted for by their pairs.",
        "items": {
          "$ref": "#/$defs/MidsurfaceLeftover"
        },
        "type": "array"
      },
      "max_thickness": {
        "description": "The thickness limit the analysis used: the thickest wall it pairs across, mm (the given\n`max_thickness` or the suggestion), not a measured thickness (see `pairs`).",
        "format": "double",
        "type": "number"
      },
      "min_thickness": {
        "description": "The thickness limit the analysis used: the thinnest wall it pairs across, mm.",
        "format": "double",
        "type": "number"
      },
      "pairs": {
        "description": "The pairs, in the order `rim` leftovers refer to.",
        "items": {
          "$ref": "#/$defs/MidsurfacePair"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      }
    },
    "required": [
      "body",
      "max_thickness",
      "min_thickness",
      "pairs",
      "leftovers",
      "clusters",
      "completeness"
    ],
    "title": "MidsurfaceAnalysis",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
