{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.hardware_callout.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.hardware_callout.add.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.hardware_callout.add.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingDimensionCorner": {
        "anyOf": [
          {
            "items": {
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "type": "object"
          }
        ],
        "description": "A corner: a point [x, y, z] in the design's frame, or {point} or {edges: [2 to 16 edges that meet there]}, or {centre: an edge that is a circle or an arc} for its centre (a hole's), with path? as an edge's."
      },
      "DrawingViewId": {
        "description": "A view's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      },
      "HoleFeatureId": {
        "description": "The Hole feature's id.",
        "minimum": 1,
        "type": "integer"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.hardware_callout.add` takes.",
    "properties": {
      "at": {
        "description": "Where the callout's text sits on paper, in millimetres from the view's centre.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "copy": {
        "default": 0,
        "description": "Which of that feature's holes, from 0, in the order `sheet.flat_pattern` lists them (default 0).",
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      },
      "corner": {
        "anyOf": [
          {
            "$ref": "#/$defs/DrawingDimensionCorner"
          },
          {
            "type": "null"
          }
        ],
        "description": "The centre of the hole's circular edge, picked as `drawing.dimension.add` picks a centre: where the leader ends\non a view of the model (found from the hardware record when omitted). Refused on a flat pattern view, whose leader ends on the hole in the flat."
      },
      "feature": {
        "$ref": "#/$defs/HoleFeatureId",
        "description": "The feature whose hole carries the hardware: the Hole feature, or the pattern or mirror that copied it\n(`sheet.flat_pattern` lists each hardware hole's feature)."
      },
      "view": {
        "$ref": "#/$defs/DrawingViewId",
        "description": "The view to put the callout on: a view of the part, or its flat pattern view."
      }
    },
    "required": [
      "view",
      "feature",
      "at"
    ],
    "title": "AddParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ArrowResult": {
        "description": "An arrowhead of a dimension on its sheet.",
        "properties": {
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
      "BranchResult": {
        "description": "One branch of a note, as the model has it now.",
        "properties": {
          "candidates": {
            "items": {
              "$ref": "#/$defs/CandidateResult"
            },
            "type": "array"
          },
          "exact": {
            "description": "What it points at was found by exact history.",
            "type": "boolean"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "point": {
            "description": "Where its leader ends, in the design's frame.",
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
          "status": {
            "description": "`ok`, `ambiguous`, `suppressed` or `lost`.",
            "type": "string"
          },
          "why": {
            "description": "Why it is lost.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "status",
          "exact"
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
      "FieldResult": {
        "description": "One field a note, or a placed symbol's text, reads.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "key": {
            "type": "string"
          },
          "source": {
            "description": "`component`, `drawing`, `sheet`, `revision`, or `prompt` for a placed symbol's.",
            "type": "string"
          },
          "state": {
            "description": "`shown`; `empty`: its source has no value for it; `lost`: its sheet documents a component\nthe design no longer has; or `unknown`: its source has no such field.",
            "type": "string"
          },
          "value": {
            "description": "What it shows, when shown.",
            "type": [
              "string",
              "null"
            ]
          },
          "why": {
            "description": "Why it is unknown.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "source",
          "key",
          "state"
        ],
        "type": "object"
      },
      "NoteLayoutResult": {
        "description": "Where a note's parts sit on its sheet, in paper millimetres from the sheet's lower-left corner (the\nframe of `drawing.scene`), as the sheet draws them.",
        "properties": {
          "arrows": {
            "description": "Each leader's arrowhead, in the same order.",
            "items": {
              "$ref": "#/$defs/ArrowResult"
            },
            "type": "array"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "leaders": {
            "description": "Each leader found, in order (its anchor's first, then its branches'): from its arrow's tip\nthrough its elbow to its end by the text, its landing included, before the arrowhead stops its\nline at its base.",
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
          "text_box": {
            "description": "Its set text's box (its lines' height and measured width): start and end along its foot, then\nend and start along its top. None when its text can't be set.",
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
            "type": [
              "array",
              "null"
            ]
          }
        },
        "required": [
          "leaders",
          "arrows"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "A note as the model has it now.",
    "properties": {
      "align": {
        "description": "Which end of its text sits at its place; absent for a note saved before alignments, whose block is centred\non it with its lines starting at the block's left edge.",
        "enum": [
          "left",
          "centre",
          "center",
          "right"
        ],
        "type": "string"
      },
      "branches": {
        "description": "Each branch, in order, as the model has it now: one lost loses only its own leader.",
        "items": {
          "$ref": "#/$defs/BranchResult"
        },
        "type": "array"
      },
      "candidates": {
        "items": {
          "$ref": "#/$defs/CandidateResult"
        },
        "type": "array"
      },
      "exact": {
        "description": "What it points at was found by exact history.",
        "type": "boolean"
      },
      "fields": {
        "description": "Each field it reads, in order, as its sheet reads it now.",
        "items": {
          "$ref": "#/$defs/FieldResult"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "layout": {
        "anyOf": [
          {
            "$ref": "#/$defs/NoteLayoutResult"
          },
          {
            "type": "null"
          }
        ],
        "description": "Where it sits on its sheet now, the model read as it is now; none when it isn't drawn."
      },
      "layout_why": {
        "description": "Why it has no layout, or no box for its text or a leader, when `status` doesn't already say it.",
        "type": [
          "string",
          "null"
        ]
      },
      "note": {
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "point": {
        "description": "Where its leader ends, in the design's frame.",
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
      "record": {
        "description": "The record, as the drawing saves it. It has no `align` for a note saved before alignments."
      },
      "status": {
        "description": "`ok`, `ambiguous`, `suppressed` or `lost`. A note that points at nothing is always `ok`.",
        "type": "string"
      },
      "text": {
        "description": "What it says now, each field read for its sheet: a field with no value says nothing.",
        "type": "string"
      },
      "warnings": {
        "description": "What to know about it: a view edited since to leave out what its leader points at, or its\ntext running off the paper.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "why": {
        "description": "Why it is lost.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "note",
      "record",
      "status",
      "exact",
      "text"
    ],
    "title": "NoteResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
