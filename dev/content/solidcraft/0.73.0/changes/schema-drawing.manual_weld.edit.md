{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.manual_weld.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.manual_weld.edit.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.manual_weld.edit.md)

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
      "DrawingManualWeldAnnotationId": {
        "description": "weld annotation id, in lowercase Crockford base32",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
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
      "ManualWeldSet": {
        "additionalProperties": false,
        "description": "A weld annotation's changes: each given field replaces the saved one.",
        "properties": {
          "at": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": [
              "array",
              "null"
            ]
          },
          "controls": {
            "anyOf": [
              {
                "$ref": "#/$defs/ManualWeldControlsParam"
              },
              {
                "type": "null"
              }
            ]
          },
          "system_b": {
            "type": [
              "boolean",
              "null"
            ]
          },
          "weld": {
            "anyOf": [
              {
                "$ref": "#/$defs/SymbolSchema"
              },
              {
                "type": "null"
              }
            ]
          }
        },
        "type": "object"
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
      "dry_run": {
        "default": false,
        "type": "boolean"
      },
      "set": {
        "$ref": "#/$defs/ManualWeldSet"
      },
      "weld": {
        "$ref": "#/$defs/DrawingManualWeldAnnotationId"
      }
    },
    "required": [
      "weld",
      "set"
    ],
    "title": "ManualWeldEditParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "properties": {
      "attention": {
        "description": "Why it needs attention (for example `system_b` saved under an `asme_y14_5` profile).",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "changed": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "dry_run": {
        "type": "boolean"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "id": {
        "description": "The weld annotation changed or removed.",
        "type": "string"
      }
    },
    "required": [
      "id",
      "changed"
    ],
    "title": "ChangeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
