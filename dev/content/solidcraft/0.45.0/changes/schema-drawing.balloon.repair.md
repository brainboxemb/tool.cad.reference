{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.balloon.repair — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.balloon.repair.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.balloon.repair.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingBalloonId": {
        "description": "A balloon's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      },
      "DrawingReferencePick": {
        "description": "What a reference names now: {edge: an edge}, {corner: a corner} or {face: a face}, each as drawing.dimension.add takes it but without path (the reference keeps its own); a candidate inspect lists is one as it stands.",
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.balloon.repair` takes: the balloon, and the edge it points at now (`{edge: …}`), on\nthe part it numbers.",
    "properties": {
      "balloon": {
        "$ref": "#/$defs/DrawingBalloonId"
      },
      "pick": {
        "$ref": "#/$defs/DrawingReferencePick"
      }
    },
    "required": [
      "balloon",
      "pick"
    ],
    "title": "RepairParams",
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "A balloon as the model has it now.",
    "properties": {
      "balloon": {
        "type": "string"
      },
      "candidates": {
        "description": "What its edge's name finds when ambiguous, or the leads when lost: never taken but by a repair.",
        "items": {
          "$ref": "#/$defs/CandidateResult"
        },
        "type": "array"
      },
      "choices": {
        "description": "With no parts list to go by, the ones it could name.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "exact": {
        "description": "Its edge was found by exact history.",
        "type": "boolean"
      },
      "item": {
        "description": "Its row's item in that list (\"1.2\").",
        "type": [
          "string",
          "null"
        ]
      },
      "occurrence": {
        "description": "The part it numbers: the ids of the occurrences its edge's body is placed through.",
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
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
      "parts_list": {
        "description": "The parts list it reads.",
        "type": [
          "string",
          "null"
        ]
      },
      "point": {
        "description": "Where its arrow ends, the middle of its edge, in the design's frame.",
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
      "row_status": {
        "description": "`ok`, `no_list`, `reference`, `no_row`, `not_found` or `unread` (its list's design can't be read).",
        "type": "string"
      },
      "status": {
        "description": "`ok`, `ambiguous`, `suppressed`, `failed` or `lost`.",
        "type": "string"
      },
      "view": {
        "type": "string"
      },
      "warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "why": {
        "description": "Why it failed or is lost.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "balloon",
      "view",
      "record",
      "occurrence",
      "status",
      "exact",
      "row_status"
    ],
    "title": "BalloonResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
