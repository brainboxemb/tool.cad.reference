{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.note.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.note.inspect.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.note.inspect.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingNoteId": {
        "description": "A note's id: 13 characters of lowercase Crockford base32.",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.note.inspect` takes.",
    "properties": {
      "note": {
        "$ref": "#/$defs/DrawingNoteId"
      }
    },
    "required": [
      "note"
    ],
    "title": "InspectParams",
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
