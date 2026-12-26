{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.dimension.attach — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.dimension.attach.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.dimension.attach.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingDimensionAttachPick": {
        "description": "What a reference goes onto: {edge: an edge}, {corner: a corner} or {face: a face}, each as drawing.dimension.add takes it, with path?: the occurrences its body is placed through, from the top.",
        "type": "object"
      },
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
              "face",
              "origin"
            ],
            "type": "string"
          },
          {
            "maximum": 63,
            "minimum": 0,
            "type": "integer"
          }
        ],
        "description": "Which of a dimension's references: `a` or `b` (a linear dimension's corners, an angle's lines, or the faces of silhouettes or of faces), `edge` (a length's or a radial dimension's), `face` (a cylinder's or a sphere's), `origin` (a set's), or a chain's point or a set's target by its number from 0."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.dimension.attach` takes: the dimension, which of its references, what that\nreference goes onto, and whether only to answer.",
    "properties": {
      "dimension": {
        "$ref": "#/$defs/DrawingDimensionId"
      },
      "dry_run": {
        "description": "True to answer what it would make, changing nothing: no undo step. Default: false.",
        "type": "boolean"
      },
      "pick": {
        "$ref": "#/$defs/DrawingDimensionAttachPick"
      },
      "slot": {
        "$ref": "#/$defs/DrawingDimensionSlot",
        "description": "As a repair's, and a length's two ends `a` (its first as measured) and `b`."
      }
    },
    "required": [
      "dimension",
      "slot",
      "pick"
    ],
    "title": "AttachParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ArrowResult": {
        "description": "An arrowhead of a dimension on its sheet.",
        "properties": {
          "end": {
            "anyOf": [
              {
                "$ref": "#/$defs/LineEnd"
              },
              {
                "type": "null"
              }
            ],
            "description": "The end of its dimension line it is at, whose style is the dimension's `first_end` or\n`second_end`; none for a note's."
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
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
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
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
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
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
              },
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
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
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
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
      "EndStyle": {
        "description": "How dimension lines and leaders end: a filled, closed or open arrowhead, an oblique stroke, a dot, an open circle or none.",
        "enum": [
          "filled_arrow",
          "closed_arrow",
          "open_arrow",
          "oblique",
          "dot",
          "open_circle",
          "none"
        ],
        "type": "string"
      },
      "LineEnd": {
        "description": "Which end of a dimension line an arrow is at, by what the dimension measures and not by where it\nis drawn: the first is at the first thing it names (a baseline set's origin, the link's earlier\npoint in a chain), and on a radius or a diameter at the rim nearest its text.",
        "enum": [
          "first",
          "second"
        ],
        "type": "string"
      },
      "MemberResult": {
        "description": "One of a chain's or a set's members as the model has it now.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "text": {
            "type": "string"
          },
          "value": {
            "description": "Model millimetres: an ordinate set's negative for a target before its origin.",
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
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "first_end": {
        "$ref": "#/$defs/EndStyle",
        "description": "How its dimension lines end at the first thing it measures from: its own end style there,\nelse its sheet's."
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
      "measured_text": {
        "description": "Its measured number as it reads with no text of its own, whenever it is measured: what a\ndimension whose text hides it would show again.",
        "type": [
          "string",
          "null"
        ]
      },
      "members": {
        "description": "A chain's members, from its first point to its last, or a set's, one for each target in its order.",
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
      "second_end": {
        "$ref": "#/$defs/EndStyle",
        "description": "How its dimension lines end at the other end: its own end style there, else its sheet's."
      },
      "status": {
        "description": "`ok`, `overridden`, `ambiguous`, `suppressed`, `failed`, `lost` or `unmeasurable`.",
        "type": "string"
      },
      "text": {
        "description": "What it shows: its text with `{value}` filled in, else the number in the drawing's units;\nnone for a chain or a set, which show their members'.",
        "type": [
          "string",
          "null"
        ]
      },
      "value": {
        "description": "What it reads: model millimetres, or degrees for an angle; a chain's overall, how far a set's farthest target is.",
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
      "first_end",
      "second_end",
      "status",
      "exact"
    ],
    "title": "DimensionResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
