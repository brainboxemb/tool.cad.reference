{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.auto_center_mark.hide — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.auto_center_mark.hide.html"
}

**Added** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.auto_center_mark.hide.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "DrawingViewId": {
        "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "at": {
        "description": "The point on the sheet, in paper millimetres from its lower-left corner.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "band_mm": {
        "default": null,
        "description": "How near the point a mark's stroke may be, in paper millimetres; 1 when left out.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "view": {
        "$ref": "#/$defs/DrawingViewId"
      }
    },
    "required": [
      "view",
      "at"
    ],
    "title": "HideParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "BoltCircleResult": {
        "description": "A bolt circle: a circle through the centres of holes laid evenly round it.",
        "properties": {
          "centre": {
            "description": "Its centre, in model millimetres.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "diameter": {
            "description": "Its diameter, in model millimetres.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "marks": {
            "description": "How many automatic marks it passes through.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "centre",
          "diameter",
          "marks"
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
      "ExclusionResult": {
        "properties": {
          "candidates": {
            "items": {
              "$ref": "#/$defs/CandidateResult"
            },
            "type": "array"
          },
          "exact": {
            "type": "boolean"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "reference": true,
          "status": {
            "type": "string"
          },
          "why": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "reference",
          "status",
          "exact"
        ],
        "type": "object"
      },
      "GridLineResult": {
        "description": "A centre line through one row or one column of a hole grid.",
        "properties": {
          "ends": {
            "description": "Its ends, the centres of the first and the last hole on it, in model millimetres.",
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
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "marks": {
            "description": "How many automatic marks it passes through.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "ends",
          "marks"
        ],
        "type": "object"
      },
      "NoBoltCircleResult": {
        "description": "A placed body's holes that make no bolt circle.",
        "properties": {
          "body": {
            "description": "The body's name; absent for marks that name no body.",
            "type": [
              "string",
              "null"
            ]
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "holes": {
            "description": "How many hole centres it has in the view, holes on one centre counted once.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "path": {
            "description": "The occurrences the body is placed through, from the top; empty for the design's own body.",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "why": {
            "type": "string"
          }
        },
        "required": [
          "holes",
          "why"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "bolt_circles": {
        "description": "The bolt circles the view's holes make, while its kinds draw them, read before exclusions:\neach is drawn while any of its holes' marks isn't hidden.",
        "items": {
          "$ref": "#/$defs/BoltCircleResult"
        },
        "type": "array"
      },
      "changed": {
        "type": "boolean"
      },
      "enabled": {
        "type": "boolean"
      },
      "exclusions": {
        "items": {
          "$ref": "#/$defs/ExclusionResult"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "grid_lines": {
        "description": "The centre lines through the rows and columns of the view's hole grids, while its kinds draw\nthem, read before exclusions: each is drawn while any of its holes' marks isn't hidden.",
        "items": {
          "$ref": "#/$defs/GridLineResult"
        },
        "type": "array"
      },
      "kinds": {
        "description": "The kinds the view draws now, while its marks are on, as `KindsParams` names them."
      },
      "no_bolt_circle": {
        "description": "Each placed body whose holes make no bolt circle, and why.",
        "items": {
          "$ref": "#/$defs/NoBoltCircleResult"
        },
        "type": "array"
      },
      "own_kinds": {
        "description": "Whether the view keeps kinds of its own; false: it follows its parent's, then the drawing's.",
        "type": "boolean"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "reason": {
        "description": "Why automatic marks cannot be scanned from the model as it is now, while the rule is on. A\ndeferred drawing's sheet may still show its last marks until `drawing.update`.",
        "type": [
          "string",
          "null"
        ]
      },
      "view": {
        "type": "string"
      }
    },
    "required": [
      "view",
      "enabled",
      "exclusions",
      "changed"
    ],
    "title": "RuleResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
