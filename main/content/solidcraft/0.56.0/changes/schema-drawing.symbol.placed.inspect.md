{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.symbol.placed.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.symbol.placed.inspect.html"
}

**Added** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.symbol.placed.inspect.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingPlacedSymbolId": {
        "description": "A placed symbol's id: 13 characters of lowercase Crockford base32.",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.symbol.placed.inspect` takes.",
    "properties": {
      "placement": {
        "$ref": "#/$defs/DrawingPlacedSymbolId"
      }
    },
    "required": [
      "placement"
    ],
    "title": "PlacedInspectParams",
    "type": "object"
  },
  "output": {
    "$defs": {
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "A placement as the model has it now, as `drawing.note.inspect` gives a note.",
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
      "fields": {
        "description": "Each field its texts read, in order, as it reads them now.",
        "items": {
          "$ref": "#/$defs/FieldResult"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "placement": {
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
      "record": {
        "description": "The record, as the drawing saves it (its angle in radians)."
      },
      "status": {
        "description": "`ok`, `ambiguous`, `suppressed` or `lost`. A placement that points at nothing is always `ok`.",
        "type": "string"
      },
      "texts": {
        "description": "What each text of its symbol says here, in piece order: each field read for its sheet, each\nprompt its answer.",
        "items": {
          "type": "string"
        },
        "type": "array"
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
      "placement",
      "record",
      "status",
      "exact",
      "texts"
    ],
    "title": "PlacedInspectResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
