{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.manual_weld.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.manual_weld.add.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.manual_weld.add.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "Contour": {
        "enum": [
          "flush",
          "convex",
          "concave"
        ],
        "type": "string"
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
      "DrawingDimensionFace": {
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
        "description": "A face: a point on it [x, y, z] in the design's frame, or {point} or {body, index} (its index among the body's faces as the model lists them), with path? as an edge's."
      },
      "DrawingViewId": {
        "description": "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms.",
        "type": "string"
      },
      "Intermittent": {
        "additionalProperties": false,
        "properties": {
          "count": {
            "format": "uint16",
            "maximum": 65535,
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "pitch_mm": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "pitch_mm"
        ],
        "type": "object"
      },
      "ManualWeldControlsParam": {
        "description": "What a weld symbol points at: `{edge: pick}` a model edge of the view (a face seen edge-on\nshows as one), or `{face: {face: pick, end: [x, y]}}` a curved face by its outline with the\nleader's end on paper from the view's centre. Dimensions are not accepted.",
        "oneOf": [
          {
            "additionalProperties": false,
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
            "properties": {
              "face": {
                "additionalProperties": false,
                "properties": {
                  "end": {
                    "items": {
                      "format": "double",
                      "type": "number"
                    },
                    "maxItems": 2,
                    "minItems": 2,
                    "type": "array"
                  },
                  "face": {
                    "$ref": "#/$defs/DrawingDimensionFace"
                  }
                },
                "required": [
                  "face",
                  "end"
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
      "SymbolKind": {
        "enum": [
          "fillet",
          "square_butt",
          "single_v_butt"
        ],
        "type": "string"
      },
      "SymbolSchema": {
        "additionalProperties": false,
        "description": "Optional manufacturing symbol, independent of bead geometry.",
        "properties": {
          "all_round": {
            "type": "boolean"
          },
          "arrow_side": {
            "anyOf": [
              {
                "$ref": "#/$defs/SymbolSide"
              },
              {
                "type": "null"
              }
            ]
          },
          "field": {
            "type": "boolean"
          },
          "other_side": {
            "anyOf": [
              {
                "$ref": "#/$defs/SymbolSide"
              },
              {
                "type": "null"
              }
            ]
          },
          "tail": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "all_round",
          "field"
        ],
        "type": "object"
      },
      "SymbolSide": {
        "additionalProperties": false,
        "properties": {
          "contour": {
            "anyOf": [
              {
                "$ref": "#/$defs/Contour"
              },
              {
                "type": "null"
              }
            ]
          },
          "intermittent": {
            "anyOf": [
              {
                "$ref": "#/$defs/Intermittent"
              },
              {
                "type": "null"
              }
            ]
          },
          "kind": {
            "$ref": "#/$defs/SymbolKind"
          },
          "length_mm": {
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "size": {
            "anyOf": [
              {
                "$ref": "#/$defs/SymbolSize"
              },
              {
                "type": "null"
              }
            ]
          }
        },
        "required": [
          "kind"
        ],
        "type": "object"
      },
      "SymbolSize": {
        "oneOf": [
          {
            "additionalProperties": false,
            "properties": {
              "kind": {
                "const": "leg",
                "type": "string"
              },
              "mm": {
                "format": "double",
                "type": "number"
              }
            },
            "required": [
              "kind",
              "mm"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "kind": {
                "const": "throat",
                "type": "string"
              },
              "mm": {
                "format": "double",
                "type": "number"
              }
            },
            "required": [
              "kind",
              "mm"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "kind": {
                "const": "deep_penetration_throat",
                "type": "string"
              },
              "mm": {
                "additionalProperties": false,
                "properties": {
                  "nominal_mm": {
                    "format": "double",
                    "type": "number"
                  },
                  "total_mm": {
                    "format": "double",
                    "type": "number"
                  }
                },
                "required": [
                  "total_mm",
                  "nominal_mm"
                ],
                "type": "object"
              }
            },
            "required": [
              "kind",
              "mm"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "kind": {
                "const": "butt_penetration",
                "type": "string"
              },
              "mm": {
                "format": "double",
                "type": "number"
              }
            },
            "required": [
              "kind",
              "mm"
            ],
            "type": "object"
          }
        ]
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "at": {
        "description": "The symbol's elbow, in millimetres of paper from the view's centre.",
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "controls": {
        "$ref": "#/$defs/ManualWeldControlsParam"
      },
      "dry_run": {
        "default": false,
        "description": "Check and answer without adding.",
        "type": "boolean"
      },
      "system_b": {
        "default": null,
        "description": "ISO 2553 system B (default false, system A): drawn only on an ISO-profile drawing — the\ndrawing's drafting profile otherwise decides the convention (AWS A2.4 on `asme_y14_5`), and\nthe choice is kept for when the profile is ISO again.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "view": {
        "$ref": "#/$defs/DrawingViewId"
      },
      "weld": {
        "$ref": "#/$defs/SymbolSchema"
      }
    },
    "required": [
      "view",
      "controls",
      "at",
      "weld"
    ],
    "title": "ManualWeldAddParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "attention": {
        "description": "Why it needs attention, each in a sentence: its reference or a refused symbol.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "drawn_to": {
        "description": "The convention the sheet draws it in now, from the drawing's drafting profile:\n`iso2553_2019_a`, `iso2553_2019_b` or `aws_a2_4_2020`.",
        "type": "string"
      },
      "dry_run": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "record": true,
      "status": {
        "description": "Its reference's status: ok, lost, ambiguous, suppressed or failed.",
        "type": "string"
      },
      "text": {
        "description": "Semantic summary of the weld symbol, when valid.",
        "type": [
          "string",
          "null"
        ]
      },
      "view": {
        "type": "string"
      },
      "weld": {
        "type": "string"
      }
    },
    "required": [
      "weld",
      "view",
      "record",
      "drawn_to",
      "status"
    ],
    "title": "ManualWeldResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
