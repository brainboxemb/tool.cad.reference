{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "weld.size_up_to — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-weld.size_up_to.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/weld.size_up_to.md)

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
      "LengthExpr": {
        "anyOf": [
          {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          {
            "maxLength": 4096,
            "minLength": 1,
            "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
            "type": "string"
          }
        ],
        "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
      },
      "NumberExpr": {
        "anyOf": [
          {
            "exclusiveMaximum": 1000000000.0,
            "exclusiveMinimum": -1000000000.0,
            "type": "number"
          },
          {
            "maxLength": 4096,
            "minLength": 1,
            "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
            "type": "string"
          }
        ],
        "description": "A number with no unit, or an expression such as \"k / 2\"."
      },
      "Point3": {
        "anyOf": [
          {
            "items": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "y": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              },
              "z": {
                "exclusiveMaximum": 1000000000.0,
                "exclusiveMinimum": -1000000000.0,
                "type": "number"
              }
            },
            "required": [
              "x",
              "y",
              "z"
            ],
            "type": "object"
          }
        ],
        "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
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
      },
      "WeldNdtParams": {
        "additionalProperties": false,
        "description": "Non-destructive testing of one weld.",
        "properties": {
          "methods": {
            "additionalProperties": {
              "format": "double",
              "type": "number"
            },
            "default": {},
            "description": "Method (VT, PT, MT, UT, RT) -> extent in per cent of the weld, above 0 and at most 100.",
            "type": "object"
          },
          "note": {
            "default": null,
            "description": "One plain line of at most 256 bytes.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "type": "object"
      },
      "WeldPickParams": {
        "additionalProperties": false,
        "description": "A fixed point, or an edge/face with a body name and exact topology index.",
        "properties": {
          "body": {
            "default": null,
            "description": "Model body name for an edge or face. A body/index pair alone means a face in groove/area/backing groups, otherwise an edge.",
            "type": [
              "string",
              "null"
            ]
          },
          "edge": {
            "anyOf": [
              {
                "$ref": "#/$defs/Point3"
              },
              {
                "type": "null"
              }
            ],
            "description": "Point on the edge in mm; requires body and index."
          },
          "face": {
            "anyOf": [
              {
                "$ref": "#/$defs/Point3"
              },
              {
                "type": "null"
              }
            ],
            "description": "Point on the face in mm; requires body and index."
          },
          "index": {
            "default": null,
            "description": "Zero-based exact edge/face index.",
            "format": "uint",
            "minimum": 0,
            "type": [
              "integer",
              "null"
            ]
          },
          "point": {
            "anyOf": [
              {
                "$ref": "#/$defs/Point3"
              },
              {
                "type": "null"
              }
            ],
            "description": "Fixed point in mm; cannot have body/index or edge/face."
          },
          "source": {
            "anyOf": [
              {
                "$ref": "#/$defs/WeldPickSource"
              },
              {
                "type": "null"
              }
            ],
            "description": "On a spot weld's fixed point: the id it has in the system it came from, kept with the point."
          }
        },
        "type": "object"
      },
      "WeldPickSource": {
        "additionalProperties": false,
        "description": "Where a spot weld's point came from. The id is used once in its system, and once among the\npoints with no system; a weld that repeats one is refused.",
        "properties": {
          "id": {
            "description": "The point's id there: 1 to 256 bytes of text.",
            "type": "string"
          },
          "system": {
            "default": null,
            "description": "The originating program or data set, as the user names it; never a file's path.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "id"
        ],
        "type": "object"
      },
      "WeldSpansParams": {
        "additionalProperties": false,
        "description": "Intermittent elements; dimensions accept length expressions in mm.",
        "properties": {
          "count": {
            "format": "uint32",
            "minimum": 0,
            "type": "integer"
          },
          "length_mm": {
            "$ref": "#/$defs/LengthExpr"
          },
          "pitch_mm": {
            "$ref": "#/$defs/LengthExpr"
          }
        },
        "required": [
          "count",
          "length_mm",
          "pitch_mm"
        ],
        "type": "object"
      },
      "WeldToMeasure": {
        "additionalProperties": false,
        "description": "Save one weld graphic, without adding timeline features or bodies.",
        "properties": {
          "add_fillet": {
            "description": "Add a fillet to the butt weld. Default: false.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "all_around": {
            "default": null,
            "description": "all around. Default: false.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "blend_toes": {
            "default": null,
            "description": "blend toes. Default: false.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "both_sides": {
            "default": null,
            "description": "both sides. Default: false.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "density": {
            "anyOf": [
              {
                "$ref": "#/$defs/NumberExpr"
              },
              {
                "type": "null"
              }
            ],
            "description": "Material density in kg/m³, as a number or unitless expression. Omitted: no mass."
          },
          "different_halves": {
            "default": null,
            "description": "different halves. Default: false.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "ends": {
            "default": null,
            "description": "End treatment: square (default), tapered or rounded.",
            "type": [
              "string",
              "null"
            ]
          },
          "face": {
            "default": null,
            "description": "Face: flat, convex or concave. Default: flat for butt/plug, convex otherwise.",
            "type": [
              "string",
              "null"
            ]
          },
          "field_weld": {
            "default": null,
            "description": "field weld. Default: false.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "filler": {
            "default": null,
            "description": "Filler metal designation, one line of at most 128 bytes.",
            "type": [
              "string",
              "null"
            ]
          },
          "groove": {
            "description": "Butt groove: square, v (default), bevel, u, j, y, hy, x or k.",
            "type": [
              "string",
              "null"
            ]
          },
          "merge_crossing": {
            "default": null,
            "description": "merge crossing. Default: true.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "ndt": {
            "anyOf": [
              {
                "$ref": "#/$defs/WeldNdtParams"
              },
              {
                "type": "null"
              }
            ],
            "description": "Non-destructive testing: methods VT, PT, MT, UT, RT with their extent in per cent, and a note."
          },
          "nugget_depth": {
            "default": null,
            "description": "A seam weld's nugget depth: the fraction, over 0 and under 1, of each sheet it reaches\ninto. Omitted: half. Drawn when spot_look is ball (the nugget alone) or marks_ball.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "overlap": {
            "anyOf": [
              {
                "$ref": "#/$defs/LengthExpr"
              },
              {
                "type": "null"
              }
            ],
            "description": "Optional overlap (mm); omitted follows h."
          },
          "passes_shown": {
            "default": null,
            "description": "passes shown. Default: false.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "penetration": {
            "description": "Butt penetration: full (default, no s) or partial (requires s).",
            "type": [
              "string",
              "null"
            ]
          },
          "penetration_shown": {
            "default": null,
            "description": "penetration shown. Default: false.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "picks": {
            "additionalProperties": {
              "items": {
                "$ref": "#/$defs/WeldPickParams"
              },
              "type": "array"
            },
            "description": "Pick groups: line, groove, point, hole, ring, area or backing (the face of a butt weld's\nbacking strip, with a backing root). Default: empty.",
            "type": [
              "object",
              "null"
            ]
          },
          "position": {
            "default": null,
            "description": "ISO 6947 main welding position: PA, PB, PC, PD, PE, PF, PG, PH, PJ or PK.",
            "type": [
              "string",
              "null"
            ]
          },
          "process": {
            "default": null,
            "description": "Optional ISO 4063 process: 1-3 digits (\"135\", group \"13\"), an optional variant (\"131-D\"), several joined by + for a hybrid (\"522+15\").",
            "type": [
              "string",
              "null"
            ]
          },
          "quality": {
            "default": null,
            "description": "Quality level: ISO 5817, ISO 10042, ISO 13919-1 or ISO 13919-2, then -B, -C or -D, e.g. \"ISO 5817-C\".",
            "type": [
              "string",
              "null"
            ]
          },
          "reference_plane": {
            "default": null,
            "description": "Reference plane: sketch.",
            "type": [
              "string",
              "null"
            ]
          },
          "root": {
            "description": "Butt root: as_welded (default), melt_through, backing_run, backing_permanent (backing strip\nleft in place, ISO 2553 M) or backing_removable (taken off after welding, MR).",
            "type": [
              "string",
              "null"
            ]
          },
          "root_gap": {
            "anyOf": [
              {
                "$ref": "#/$defs/LengthExpr"
              },
              {
                "type": "null"
              }
            ],
            "description": "Optional root gap in mm (zero is allowed)."
          },
          "sharp_mitre": {
            "default": null,
            "description": "sharp mitre. Default: false.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "sheet_picked": {
            "default": null,
            "description": "sheet picked. Default: false.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "side": {
            "default": null,
            "description": "Semantic side: arrow (default) or other.",
            "type": [
              "string",
              "null"
            ]
          },
          "size": {
            "description": "Any value: not read when the size is measured."
          },
          "size_by_leg": {
            "default": null,
            "description": "size by leg. Default: false.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "spans": {
            "anyOf": [
              {
                "$ref": "#/$defs/WeldSpansParams"
              },
              {
                "type": "null"
              }
            ],
            "description": "Optional intermittent elements: count, length_mm and pitch_mm."
          },
          "spot_look": {
            "default": null,
            "description": "Spot appearance: marks, ball, marks_ball, marks_pin, pin or dent.",
            "type": [
              "string",
              "null"
            ]
          },
          "staggered": {
            "default": null,
            "description": "staggered. Default: false.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "symbol": {
            "description": "Any value: not read when the size is measured."
          },
          "symbol_standard": {
            "description": "Symbol convention: iso2553_2019_a (default), iso2553_2019_b or aws_a2_4_2020.",
            "type": [
              "string",
              "null"
            ]
          },
          "tack_mode": {
            "description": "Tack placement: pitch (default), count or points. Size n is a positive integer.",
            "type": [
              "string",
              "null"
            ]
          },
          "tail_text": {
            "default": null,
            "description": "Free text for the symbol's tail, one line of at most 256 bytes.",
            "type": [
              "string",
              "null"
            ]
          },
          "tangent_chain": {
            "default": null,
            "description": "tangent chain. Default: false.",
            "type": [
              "boolean",
              "null"
            ]
          },
          "treatment": {
            "anyOf": [
              {
                "$ref": "#/$defs/WeldTreatmentParams"
              },
              {
                "type": "null"
              }
            ],
            "description": "Pre-heat, post-weld heat treatment and low hydrogen, as the WPS or drawing gives them."
          },
          "weld_type": {
            "description": "Type id: fillet, butt, edge, plug, spot, seam, stud, surfacing or tack.",
            "type": "string"
          },
          "wps": {
            "default": null,
            "description": "Welding procedure specification reference, one line of at most 64 bytes.",
            "type": [
              "string",
              "null"
            ]
          },
          "wrap_corners": {
            "default": null,
            "description": "wrap corners (an edge weld's cap round its path's corners, not following the material).\nDefault: false.",
            "type": [
              "boolean",
              "null"
            ]
          }
        },
        "required": [
          "weld_type"
        ],
        "type": "object"
      },
      "WeldTreatmentParams": {
        "additionalProperties": false,
        "description": "A weld's treatment; at least one field set.",
        "properties": {
          "low_hydrogen": {
            "default": false,
            "description": "Low-hydrogen consumables and practice required.",
            "type": "boolean"
          },
          "preheat": {
            "default": null,
            "description": "Pre-heat, one plain line of at most 64 bytes, e.g. \"min 100 °C\".",
            "type": [
              "string",
              "null"
            ]
          },
          "pwht": {
            "default": null,
            "description": "Post-weld heat treatment, one plain line of at most 128 bytes.",
            "type": [
              "string",
              "null"
            ]
          }
        },
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Measure a fillet weld's size up to a picked edge, face or vertex, once: nothing is saved.",
    "properties": {
      "size": {
        "description": "The size measured: z, a, z1 or z2 (fillet welds).",
        "type": "string"
      },
      "target": {
        "$ref": "#/$defs/WeldPickParams",
        "description": "The edge, face or fixed point (a vertex) the size goes up to."
      },
      "weld": {
        "$ref": "#/$defs/WeldToMeasure",
        "description": "The weld as weld.create takes it; its line picks name the joint. Its sizes and symbol are\nnot read."
      }
    },
    "required": [
      "weld",
      "size",
      "target"
    ],
    "title": "WeldSizeUpToParams",
    "type": "object"
  },
  "output": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "The size measured, for the size field.",
    "properties": {
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "value_mm": {
        "description": "The size in mm.",
        "format": "double",
        "type": "number"
      }
    },
    "required": [
      "value_mm"
    ],
    "title": "WeldSizeMeasured",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
