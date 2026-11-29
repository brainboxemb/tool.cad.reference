{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.note.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.note.add.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.note.add.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "AnchorParam": {
        "description": "What a note belongs to.",
        "oneOf": [
          {
            "additionalProperties": false,
            "description": "A sheet, by id or name.",
            "properties": {
              "sheet": {
                "type": "string"
              }
            },
            "required": [
              "sheet"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "view": {
                "$ref": "#/$defs/DrawingViewId"
              }
            },
            "required": [
              "view"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "An edge of the view's model: its leader ends on the edge's middle.",
            "properties": {
              "edge": {
                "additionalProperties": false,
                "properties": {
                  "edge": {
                    "$ref": "#/$defs/DrawingDimensionEdge"
                  },
                  "view": {
                    "$ref": "#/$defs/DrawingViewId"
                  }
                },
                "required": [
                  "view",
                  "edge"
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
            "description": "A corner or a centre of the view's model: its leader ends there.",
            "properties": {
              "corner": {
                "additionalProperties": false,
                "properties": {
                  "corner": {
                    "$ref": "#/$defs/DrawingDimensionCorner"
                  },
                  "view": {
                    "$ref": "#/$defs/DrawingViewId"
                  }
                },
                "required": [
                  "view",
                  "corner"
                ],
                "type": "object"
              }
            },
            "required": [
              "corner"
            ],
            "type": "object"
          }
        ]
      },
      "BranchParam": {
        "description": "Another leader of a note on a view, picked as its anchor's edge or corner is.",
        "oneOf": [
          {
            "additionalProperties": false,
            "description": "Its leader ends on the edge's middle.",
            "properties": {
              "edge": {
                "$ref": "#/$defs/DrawingDimensionEdge"
              }
            },
            "required": [
              "edge"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "Its leader ends on the corner or the centre.",
            "properties": {
              "corner": {
                "$ref": "#/$defs/DrawingDimensionCorner"
              }
            },
            "required": [
              "corner"
            ],
            "type": "object"
          }
        ]
      },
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
      "DrawingDimensionEdge": {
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
        "description": "An edge: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's edges as the model lists them), with path?: the ids of the occurrences its body is placed through, from the top."
      },
      "DrawingViewId": {
        "description": "A view's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      },
      "NoteContent": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "type": "array"
          }
        ],
        "description": "What a note says: plain text, or a list of {text} and {field: {source: component|drawing|sheet|revision, key, format?}}."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.note.add` takes.",
    "properties": {
      "anchor": {
        "$ref": "#/$defs/AnchorParam"
      },
      "at": {
        "description": "Where it sits on paper, in millimetres from its sheet's lower-left corner, or from its view's centre.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "branches": {
        "description": "More leaders, for a note on a view: 16 leaders in all, its anchor's included.",
        "items": {
          "$ref": "#/$defs/BranchParam"
        },
        "type": "array"
      },
      "cap_mm": {
        "description": "The height of its capitals on paper, in millimetres: 0.5 to 100.",
        "format": "double",
        "type": "number"
      },
      "content": {
        "$ref": "#/$defs/NoteContent"
      }
    },
    "required": [
      "anchor",
      "at",
      "content"
    ],
    "title": "AddParams",
    "type": "object"
  },
  "output": {
    "$defs": {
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
      "FieldResult": {
        "description": "One field a note reads.",
        "properties": {
          "key": {
            "type": "string"
          },
          "source": {
            "description": "`component`, `drawing`, `sheet` or `revision`.",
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "A note as the model has it now.",
    "properties": {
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
        "description": "The record, as the drawing saves it."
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
        "description": "What to know about it: a view edited since to leave out what its leader points at.",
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
