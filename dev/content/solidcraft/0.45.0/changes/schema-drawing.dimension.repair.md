{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.dimension.repair — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.dimension.repair.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.dimension.repair.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingDimensionId": {
        "description": "A dimension's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      },
      "DrawingDimensionSlot": {
        "anyOf": [
          {
            "enum": [
              "a",
              "b",
              "edge",
              "face"
            ],
            "type": "string"
          },
          {
            "maximum": 63,
            "minimum": 0,
            "type": "integer"
          }
        ],
        "description": "Which of a dimension's references: `a` or `b` (a linear dimension's corners, an angle's edges, or the faces of silhouettes or of faces), `edge` (a length's or a radial dimension's), `face` (a cylinder's or a sphere's), or a chain's point by its number from 0."
      },
      "DrawingReferencePick": {
        "description": "What a reference names now: {edge: an edge}, {corner: a corner} or {face: a face}, each as drawing.dimension.add takes it but without path (the reference keeps its own); a candidate inspect lists is one as it stands.",
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.dimension.repair` takes: the dimension, which of its references, and what that\nreference names now.",
    "properties": {
      "dimension": {
        "$ref": "#/$defs/DrawingDimensionId"
      },
      "pick": {
        "$ref": "#/$defs/DrawingReferencePick"
      },
      "slot": {
        "$ref": "#/$defs/DrawingDimensionSlot"
      }
    },
    "required": [
      "dimension",
      "slot",
      "pick"
    ],
    "title": "RepairParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ArrowResult": {
        "description": "An arrowhead of a dimension on its sheet.",
        "properties": {
          "points": {
            "description": "The unit direction it points in.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "tip": {
            "description": "Its tip: paper millimetres from the sheet's lower-left corner.",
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
          "tip",
          "points"
        ],
        "type": "object"
      },
      "CandidateResult": {
        "description": "One of the things an ambiguous reference's name finds, or a lead a lost one lists: as it stands,\na repair's pick.",
        "oneOf": [
          {
            "additionalProperties": false,
            "description": "An edge, as `{body, index}` names it.",
            "properties": {
              "edge": {
                "properties": {
                  "body": {
                    "type": "string"
                  },
                  "index": {
                    "format": "uint",
                    "minimum": 0,
                    "type": "integer"
                  }
                },
                "required": [
                  "body",
                  "index"
                ],
                "type": "object"
              }
            },
            "required": [
              "edge"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "A point where the named edges meet, in the design's frame.",
            "properties": {
              "corner": {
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
              "corner"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "A face, as `{body, index}` names it.",
            "properties": {
              "face": {
                "properties": {
                  "body": {
                    "type": "string"
                  },
                  "index": {
                    "format": "uint",
                    "minimum": 0,
                    "type": "integer"
                  }
                },
                "required": [
                  "body",
                  "index"
                ],
                "type": "object"
              }
            },
            "required": [
              "face"
            ],
            "type": "object"
          }
        ]
      },
      "DimensionLayoutResult": {
        "description": "Where a dimension's parts sit on its view's sheet, in paper millimetres from the sheet's lower-left\ncorner (the frame of `drawing.scene`): its lines as laid out, before an arrowhead stops one at its\nbase. The ink, a descender included, is in `drawing.scene`'s `objects[].bounds_mm`.",
        "properties": {
          "arrows": {
            "items": {
              "$ref": "#/$defs/ArrowResult"
            },
            "type": "array"
          },
          "dimension_lines": {
            "description": "Lines and arcs from arrow tip to arrow tip, with any run-on to a text outside.",
            "items": {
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
            "type": "array"
          },
          "extension_lines": {
            "description": "Each from near what it measures to past the dimension line; a chain's shared one once.",
            "items": {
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
            "type": "array"
          },
          "text_boxes": {
            "description": "Each set text's box, as the arrows fit by (its cap height and measured width): start and end on\nthe line's side, then end and start on the far side, so it reads from its first corner to its\nsecond. A chain has one for each member, from its first point.",
            "items": {
              "items": {
                "items": {
                  "format": "double",
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "maxItems": 4,
              "minItems": 4,
              "type": "array"
            },
            "type": "array"
          }
        },
        "required": [
          "extension_lines",
          "dimension_lines",
          "arrows",
          "text_boxes"
        ],
        "type": "object"
      },
      "MemberResult": {
        "description": "One of a chain's members as the model has it now.",
        "properties": {
          "text": {
            "type": "string"
          },
          "value": {
            "description": "Model millimetres.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "value",
          "text"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "A dimension as the model has it now.",
    "properties": {
      "candidates": {
        "description": "What its name finds when ambiguous, or the leads when lost: never taken but by a repair.",
        "items": {
          "$ref": "#/$defs/CandidateResult"
        },
        "type": "array"
      },
      "dimension": {
        "type": "string"
      },
      "dry_run": {
        "description": "`true` for a dry run of `drawing.dimension.add`, which added nothing; left out otherwise.",
        "type": "boolean"
      },
      "exact": {
        "description": "Every name it measures was found by exact history.",
        "type": "boolean"
      },
      "foreshortened": {
        "description": "Whether a measured line leaves the view's plane, so the view shows it shorter.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "last_good": {
        "description": "When it has no value now: the last one it read, kept when the design is saved, as `value` gives it.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "layout": {
        "anyOf": [
          {
            "$ref": "#/$defs/DimensionLayoutResult"
          },
          {
            "type": "null"
          }
        ],
        "description": "Where it sits on its view's sheet now, the model read as it is now; none when it isn't drawn."
      },
      "layout_why": {
        "description": "Why it has no layout, or no box for its text, when `status` doesn't already say it.",
        "type": [
          "string",
          "null"
        ]
      },
      "members": {
        "description": "A chain's members, from its first point to its last.",
        "items": {
          "$ref": "#/$defs/MemberResult"
        },
        "type": "array"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "record": {
        "description": "The record, as the drawing saves it."
      },
      "status": {
        "description": "`ok`, `overridden`, `ambiguous`, `suppressed`, `failed`, `lost` or `unmeasurable`.",
        "type": "string"
      },
      "text": {
        "description": "What it shows: the text given, else the number in the drawing's units; none for a chain,\nwhich shows its members'.",
        "type": [
          "string",
          "null"
        ]
      },
      "value": {
        "description": "What it reads: model millimetres, or degrees for an angle; a chain's overall.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "view": {
        "type": "string"
      },
      "warnings": {
        "description": "What to know about it: a view edited since to leave out what it points at.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "why": {
        "description": "Why it failed, is lost or is unmeasurable.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "dimension",
      "view",
      "record",
      "status",
      "exact"
    ],
    "title": "DimensionResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
