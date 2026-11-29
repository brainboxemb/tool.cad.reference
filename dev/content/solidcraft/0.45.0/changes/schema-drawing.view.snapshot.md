{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.view.snapshot — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.view.snapshot.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.view.snapshot.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "AlongParam": {
        "description": "Which way a linear measurement reads.",
        "enum": [
          "x",
          "y"
        ],
        "type": "string"
      },
      "AngleFromParam": {
        "anyOf": [
          {
            "$ref": "#/$defs/ViewLineParam"
          },
          {
            "items": {
              "$ref": "#/$defs/Point3"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        ],
        "description": "The line an angle is read from: the view's own, or a line through two model points."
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
      "DrawingScale": {
        "description": "The scale as paper:model text, such as \"1:2\" or \"5:1\", from 1:100000 to 1000:1. When not given, the largest ISO 5455 scale at which the view fits the sheet's drawing area.",
        "pattern": "^[0-9]+(\\.[0-9]+)?:[0-9]+(\\.[0-9]+)?$",
        "type": "string"
      },
      "DrawingView": {
        "anyOf": [
          {
            "enum": [
              "front",
              "back",
              "top",
              "bottom",
              "left",
              "right",
              "iso_front_right",
              "iso_front_left",
              "iso_back_right",
              "iso_back_left",
              "iso"
            ],
            "type": "string"
          },
          {
            "additionalProperties": false,
            "properties": {
              "direction": {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "origin": {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "up": {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              }
            },
            "required": [
              "direction",
              "up"
            ],
            "type": "object"
          }
        ],
        "description": "Which way the view looks: a named view (front when not given; iso is iso_front_right), or {direction, up, origin?}: the line of sight, the way up the paper (not along the direction) and the point the view's plane passes through (the world origin when not given)."
      },
      "MeasureParam": {
        "description": "A value to read on a view, from model points in the design's frame.",
        "oneOf": [
          {
            "additionalProperties": false,
            "description": "How far apart two points are along the view's x or y.",
            "properties": {
              "linear": {
                "additionalProperties": false,
                "properties": {
                  "along": {
                    "$ref": "#/$defs/AlongParam"
                  },
                  "from": {
                    "$ref": "#/$defs/Point3"
                  },
                  "to": {
                    "$ref": "#/$defs/Point3"
                  }
                },
                "required": [
                  "along",
                  "from",
                  "to"
                ],
                "type": "object"
              }
            },
            "required": [
              "linear"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "How far apart two points are as the view shows them.",
            "properties": {
              "aligned": {
                "additionalProperties": false,
                "properties": {
                  "from": {
                    "$ref": "#/$defs/Point3"
                  },
                  "to": {
                    "$ref": "#/$defs/Point3"
                  }
                },
                "required": [
                  "from",
                  "to"
                ],
                "type": "object"
              }
            },
            "required": [
              "aligned"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "The angle of the line `edge` runs, from its first point, as the view shows it.",
            "properties": {
              "angle": {
                "additionalProperties": false,
                "properties": {
                  "edge": {
                    "items": {
                      "$ref": "#/$defs/Point3"
                    },
                    "maxItems": 2,
                    "minItems": 2,
                    "type": "array"
                  },
                  "from": {
                    "$ref": "#/$defs/AngleFromParam"
                  }
                },
                "required": [
                  "edge",
                  "from"
                ],
                "type": "object"
              }
            },
            "required": [
              "angle"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "A circle's or an arc's radius: the view must see it face on.",
            "properties": {
              "radius": {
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
              }
            },
            "required": [
              "radius"
            ],
            "type": "object"
          }
        ]
      },
      "Point2": {
        "anyOf": [
          {
            "items": {
              "exclusiveMaximum": 1000000000.0,
              "exclusiveMinimum": -1000000000.0,
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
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
              }
            },
            "required": [
              "x",
              "y"
            ],
            "type": "object"
          }
        ],
        "description": "A sketch point in mm: [x, y] or {\"x\", \"y\"}."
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
      "SnapshotSheet": {
        "additionalProperties": false,
        "description": "The page the view fits and centres on (A3 landscape at 300 dpi when not given).",
        "properties": {
          "dpi": {
            "maximum": 2400.0,
            "minimum": 25.0,
            "type": "number"
          },
          "orientation": {
            "enum": [
              "landscape",
              "portrait"
            ],
            "type": "string"
          },
          "size": {
            "anyOf": [
              {
                "additionalProperties": false,
                "properties": {
                  "standard": {
                    "enum": [
                      "a0",
                      "a1",
                      "a2",
                      "a3",
                      "a4",
                      "a5",
                      "letter",
                      "legal",
                      "ansi_a",
                      "ansi_b",
                      "ansi_c",
                      "ansi_d",
                      "ansi_e",
                      "ansi_f",
                      "arch_a",
                      "arch_b",
                      "arch_c",
                      "arch_d",
                      "arch_e",
                      "arch_e1"
                    ],
                    "type": "string"
                  }
                },
                "required": [
                  "standard"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "custom": {
                    "additionalProperties": false,
                    "properties": {
                      "sides_mm": {
                        "items": {
                          "exclusiveMinimum": 0,
                          "type": "number"
                        },
                        "maxItems": 2,
                        "minItems": 2,
                        "type": "array"
                      }
                    },
                    "required": [
                      "sides_mm"
                    ],
                    "type": "object"
                  }
                },
                "required": [
                  "custom"
                ],
                "type": "object"
              }
            ]
          }
        },
        "type": "object"
      },
      "SourceParam": {
        "additionalProperties": false,
        "description": "What a view draws: occurrence paths from the design's root, each the subtree it places, with\n`[]` for the design's own bodies.",
        "properties": {
          "occurrences": {
            "items": {
              "items": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              "type": "array"
            },
            "type": "array"
          }
        },
        "required": [
          "occurrences"
        ],
        "type": "object"
      },
      "TangentEdges": {
        "description": "Edges where faces meet smoothly: hide (the default) or show.",
        "enum": [
          "hide",
          "show"
        ],
        "type": "string"
      },
      "ViewChord": {
        "description": "The chord, in paper millimetres, of the meshes a view's lines are sampled from (0.01 when not given): a sampling setting, never an accuracy promise.",
        "maximum": 1.0,
        "minimum": 0.001,
        "type": "number"
      },
      "ViewLineParam": {
        "description": "One of the view's own lines.",
        "enum": [
          "horizontal",
          "vertical"
        ],
        "type": "string"
      },
      "VisualStyle": {
        "description": "How the model draws: visible (the default), visible_hidden, shaded, shaded_visible or shaded_visible_hidden.",
        "enum": [
          "visible",
          "visible_hidden",
          "shaded",
          "shaded_visible",
          "shaded_visible_hidden"
        ],
        "type": "string"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.view.snapshot` takes: the view's settings, the page it fits on, and where its\ncentre goes.",
    "properties": {
      "chord_mm": {
        "$ref": "#/$defs/ViewChord"
      },
      "decimals": {
        "description": "The decimals of the labels, 0 to 6 (2 when not given).",
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "hide": {
        "default": [],
        "description": "Occurrence paths left out of this view, with everything under them (none when not given).",
        "items": {
          "items": {
            "format": "uint64",
            "minimum": 0,
            "type": "integer"
          },
          "type": "array"
        },
        "type": "array"
      },
      "max_error_mm": {
        "description": "The accuracy the lines must certify, in paper millimetres: a check, never a setting. When\nnot given, the reply says what they achieved.",
        "format": "double",
        "type": "number"
      },
      "measure": {
        "description": "Values to read on the view, as it shows them, with their labels: at most 100.",
        "items": {
          "$ref": "#/$defs/MeasureParam"
        },
        "type": "array"
      },
      "position_mm": {
        "$ref": "#/$defs/Point2",
        "description": "Where the view's centre goes on the sheet, in paper millimetres from its lower-left\ncorner (the sheet's centre when not given)."
      },
      "reference_hides_model": {
        "default": false,
        "description": "Whether reference parts hide the model's lines behind them (false when not given).",
        "type": "boolean"
      },
      "reference_shown_percent": {
        "default": 0.0,
        "description": "How far the view's boundary grows from the model's box towards the box that also holds its\nreference parts, each side on its own: 0 to 100 (0 when not given).",
        "format": "double",
        "type": "number"
      },
      "reference_style": {
        "$ref": "#/$defs/VisualStyle"
      },
      "scale": {
        "$ref": "#/$defs/DrawingScale"
      },
      "scene": {
        "default": false,
        "description": "Whether the reply carries the view's lines as a paper scene of the sheet (`scene`), the\nstrokes the sheet writers draw (false when not given).",
        "type": "boolean"
      },
      "sheet": {
        "$ref": "#/$defs/SnapshotSheet",
        "default": {
          "dpi": 300.0,
          "orientation": "landscape",
          "size": {
            "standard": "a3"
          }
        }
      },
      "source": {
        "$ref": "#/$defs/SourceParam",
        "description": "The occurrence subtrees the view draws (every body the design places when not given)."
      },
      "tangent_edges": {
        "$ref": "#/$defs/TangentEdges"
      },
      "units": {
        "description": "The length unit of the labels, `mm`, `cm`, `m`, `in` or `ft` (the design's when not given).",
        "type": "string"
      },
      "view": {
        "$ref": "#/$defs/DrawingView"
      },
      "visual_style": {
        "$ref": "#/$defs/VisualStyle"
      }
    },
    "title": "SnapshotParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "BoxResult": {
        "description": "A box on the sheet, in paper millimetres.",
        "properties": {
          "max": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "min": {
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
          "min",
          "max"
        ],
        "type": "object"
      },
      "CurveAccuracy": {
        "anyOf": [
          {
            "additionalProperties": false,
            "properties": {
              "kind": {
                "const": "analytic"
              }
            },
            "required": [
              "kind"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "kind": {
                "const": "bounded"
              },
              "max_deviation_mm": {
                "minimum": 0,
                "type": "number"
              }
            },
            "required": [
              "kind",
              "max_deviation_mm"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "kind": {
                "const": "sampled"
              },
              "max_sample_deviation_mm": {
                "minimum": 0,
                "type": "number"
              }
            },
            "required": [
              "kind",
              "max_sample_deviation_mm"
            ],
            "type": "object"
          }
        ]
      },
      "ExtentsResult": {
        "description": "A view's extents on its own plane, in model millimetres.",
        "properties": {
          "error_mm": {
            "description": "How far the display mesh may lie inside a curved face: the largest display tolerance.",
            "format": "double",
            "type": "number"
          },
          "max": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "min": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "provenance": {
            "description": "`display_mesh` or `flat_pattern`; with a placeholder, why: `past_walk_limit`, `no_bodies`,\n`not_placed`, `nothing_chosen` or `no_flat`.",
            "type": "string"
          },
          "status": {
            "description": "`approximate`: measured on the display mesh; `exact`: a flat pattern view's flat; `placeholder`:\nnothing to measure, so the box is the placeholder's.",
            "type": "string"
          }
        },
        "required": [
          "min",
          "max",
          "error_mm",
          "status",
          "provenance"
        ],
        "type": "object"
      },
      "LineResult": {
        "description": "One source's lines in a view: a placed body's edge or silhouette.",
        "properties": {
          "body": {
            "description": "Its body's name in its definition.",
            "type": "string"
          },
          "occurrence": {
            "description": "The occurrences that place its body, from the design's root.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "pieces": {
            "items": {
              "$ref": "#/$defs/PieceResult"
            },
            "type": "array"
          },
          "reference": {
            "description": "Whether the body is a reference part: an occurrence on its path counts as reference.",
            "type": "boolean"
          },
          "source": {
            "$ref": "#/$defs/LineSourceResult"
          }
        },
        "required": [
          "occurrence",
          "body",
          "reference",
          "source",
          "pieces"
        ],
        "type": "object"
      },
      "LineSourceResult": {
        "description": "What drew a line: an edge of the body (as `model.edges` numbers them), or a silhouette across\none of its faces.",
        "oneOf": [
          {
            "properties": {
              "edge": {
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              },
              "kind": {
                "const": "edge",
                "type": "string"
              },
              "tangent": {
                "type": "boolean"
              }
            },
            "required": [
              "kind",
              "edge",
              "tangent"
            ],
            "type": "object"
          },
          {
            "properties": {
              "face": {
                "format": "uint",
                "minimum": 0,
                "type": "integer"
              },
              "kind": {
                "const": "silhouette",
                "type": "string"
              }
            },
            "required": [
              "kind",
              "face"
            ],
            "type": "object"
          }
        ]
      },
      "LinesStatsResult": {
        "description": "What working out the lines cost, as the view DXF reports it.",
        "properties": {
          "bodies": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "occlusion_ms": {
            "format": "double",
            "type": "number"
          },
          "prepare_ms": {
            "format": "double",
            "type": "number"
          },
          "projection_ms": {
            "format": "double",
            "type": "number"
          },
          "segments": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "shared_meshes": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "triangles": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "bodies",
          "shared_meshes",
          "triangles",
          "segments",
          "prepare_ms",
          "projection_ms",
          "occlusion_ms"
        ],
        "type": "object"
      },
      "LinesStatusResult": {
        "description": "What a view's lines are and how they were made.",
        "properties": {
          "chord_mm": {
            "description": "The chord asked for on paper, and of the meshes in model millimetres.",
            "format": "double",
            "type": "number"
          },
          "covered_pieces": {
            "description": "Pieces drawn where another source lay too.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "lines": {
            "description": "`exact` when no piece is sampled (analytic, or within a proven bound), else `approximate`.",
            "type": "string"
          },
          "model_chord_mm": {
            "format": "double",
            "type": "number"
          },
          "provenance": {
            "description": "`hidden_lines` (every body drawn from its exact curves and surfaces), `mesh_projection` (every\nbody from its mesh) or `hidden_lines_and_mesh_projection`.",
            "type": "string"
          },
          "uncertain_pieces": {
            "description": "Exact pieces whose visibility couldn't be told, drawn as visible (none from the meshes).",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "lines",
          "provenance",
          "chord_mm",
          "model_chord_mm",
          "uncertain_pieces",
          "covered_pieces"
        ],
        "type": "object"
      },
      "MeasurementResult": {
        "description": "A value read on a view.",
        "properties": {
          "foreshortened": {
            "description": "A measured line isn't parallel to the view's plane, so the model's value differs.",
            "type": "boolean"
          },
          "kind": {
            "description": "`linear`, `aligned`, `angle` or `radius`.",
            "type": "string"
          },
          "label": {
            "type": "string"
          },
          "meaning": {
            "description": "Always `projected`: as the view shows it.",
            "type": "string"
          },
          "paper_mm": {
            "description": "That length on paper, at the view's scale.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "status": {
            "description": "`exact`, or `approximate` for an edge found again only by its pieces.",
            "type": "string"
          },
          "value_mm": {
            "description": "A length, in model millimetres.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "value_rad": {
            "description": "An angle, in radians.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          }
        },
        "required": [
          "kind",
          "label",
          "meaning",
          "foreshortened",
          "status"
        ],
        "type": "object"
      },
      "PaperSegment": {
        "anyOf": [
          {
            "additionalProperties": false,
            "properties": {
              "a": {
                "items": {
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "b": {
                "items": {
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "type": {
                "const": "line"
              }
            },
            "required": [
              "type",
              "a",
              "b"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "center": {
                "items": {
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "radius": {
                "type": "number"
              },
              "start": {
                "type": "number"
              },
              "sweep": {
                "type": "number"
              },
              "type": {
                "const": "arc"
              }
            },
            "required": [
              "type",
              "center",
              "radius",
              "start",
              "sweep"
            ],
            "type": "object"
          }
        ]
      },
      "PictureResult": {
        "description": "A view's picture: the pixel grid of its boundary at the sheet's dpi, rounded outward.",
        "properties": {
          "dpi": {
            "format": "double",
            "type": "number"
          },
          "pixels": {
            "items": {
              "format": "uint32",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "rect_mm": {
            "$ref": "#/$defs/BoxResult"
          }
        },
        "required": [
          "pixels",
          "dpi",
          "rect_mm"
        ],
        "type": "object"
      },
      "PieceResult": {
        "description": "A run of a line at one visibility, on the sheet.",
        "properties": {
          "accuracy": {
            "$ref": "#/$defs/CurveAccuracy"
          },
          "path": {
            "items": {
              "$ref": "#/$defs/PaperSegment"
            },
            "type": "array"
          },
          "visibility": {
            "description": "`visible` or `hidden`.",
            "type": "string"
          }
        },
        "required": [
          "visibility",
          "path",
          "accuracy"
        ],
        "type": "object"
      },
      "ScaleResult": {
        "description": "The scale the view was drawn at.",
        "properties": {
          "factor": {
            "format": "double",
            "type": "number"
          },
          "fitted": {
            "description": "Whether the scale was worked out to fit the sheet rather than given.",
            "type": "boolean"
          },
          "text": {
            "type": "string"
          }
        },
        "required": [
          "text",
          "factor",
          "fitted"
        ],
        "type": "object"
      },
      "SnapshotSheet": {
        "additionalProperties": false,
        "description": "The page the view fits and centres on (A3 landscape at 300 dpi when not given).",
        "properties": {
          "dpi": {
            "maximum": 2400.0,
            "minimum": 25.0,
            "type": "number"
          },
          "orientation": {
            "enum": [
              "landscape",
              "portrait"
            ],
            "type": "string"
          },
          "size": {
            "anyOf": [
              {
                "additionalProperties": false,
                "properties": {
                  "standard": {
                    "enum": [
                      "a0",
                      "a1",
                      "a2",
                      "a3",
                      "a4",
                      "a5",
                      "letter",
                      "legal",
                      "ansi_a",
                      "ansi_b",
                      "ansi_c",
                      "ansi_d",
                      "ansi_e",
                      "ansi_f",
                      "arch_a",
                      "arch_b",
                      "arch_c",
                      "arch_d",
                      "arch_e",
                      "arch_e1"
                    ],
                    "type": "string"
                  }
                },
                "required": [
                  "standard"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "custom": {
                    "additionalProperties": false,
                    "properties": {
                      "sides_mm": {
                        "items": {
                          "exclusiveMinimum": 0,
                          "type": "number"
                        },
                        "maxItems": 2,
                        "minItems": 2,
                        "type": "array"
                      }
                    },
                    "required": [
                      "sides_mm"
                    ],
                    "type": "object"
                  }
                },
                "required": [
                  "custom"
                ],
                "type": "object"
              }
            ]
          }
        },
        "type": "object"
      },
      "SourceResult": {
        "description": "What the view was drawn from.",
        "properties": {
          "bodies": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "timeline_at_end": {
            "description": "Whether the timeline marker is at the end; otherwise the view shows the rolled-back model.",
            "type": "boolean"
          }
        },
        "required": [
          "bodies",
          "timeline_at_end"
        ],
        "type": "object"
      },
      "ThreadPieceResult": {
        "description": "A run of a thread line at one visibility, in paper millimetres.",
        "properties": {
          "path": {
            "items": {
              "$ref": "#/$defs/PaperSegment"
            },
            "type": "array"
          },
          "stroke": {
            "description": "`root`: the root diameter's line, drawn thin (a three-quarter arc seen end on); `limit`: the\nline across where the thread stops inside its face.",
            "type": "string"
          },
          "visibility": {
            "description": "`visible` or `hidden`.",
            "type": "string"
          }
        },
        "required": [
          "stroke",
          "visibility",
          "path"
        ],
        "type": "object"
      },
      "ThreadResult": {
        "description": "One cosmetic thread's lines in a view.",
        "properties": {
          "body": {
            "description": "Its body's name in its definition.",
            "type": "string"
          },
          "occurrence": {
            "description": "The occurrences that place its body, from the design's root.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          },
          "pieces": {
            "items": {
              "$ref": "#/$defs/ThreadPieceResult"
            },
            "type": "array"
          },
          "reference": {
            "description": "Whether the body is a reference part.",
            "type": "boolean"
          }
        },
        "required": [
          "occurrence",
          "body",
          "reference",
          "pieces"
        ],
        "type": "object"
      },
      "ViewPaperScene": {
        "additionalProperties": false,
        "properties": {
          "groups": {
            "items": {
              "additionalProperties": false,
              "properties": {
                "items": {
                  "items": {
                    "additionalProperties": false,
                    "properties": {
                      "closed": {
                        "type": "boolean"
                      },
                      "kind": {
                        "const": "stroke"
                      },
                      "path": {
                        "items": {
                          "$ref": "#/$defs/PaperSegment"
                        },
                        "type": "array"
                      },
                      "pattern": {
                        "additionalProperties": false,
                        "properties": {
                          "lengths_mm": {
                            "items": {
                              "exclusiveMinimum": 0,
                              "maximum": 1000.0,
                              "type": "number"
                            },
                            "maxItems": 12,
                            "minItems": 2,
                            "type": "array"
                          },
                          "phase_mm": {
                            "minimum": 0,
                            "type": "number"
                          }
                        },
                        "required": [
                          "lengths_mm",
                          "phase_mm"
                        ],
                        "type": "object"
                      },
                      "width_mm": {
                        "exclusiveMinimum": 0,
                        "type": "number"
                      }
                    },
                    "required": [
                      "kind",
                      "path",
                      "closed",
                      "width_mm"
                    ],
                    "type": "object"
                  },
                  "type": "array"
                },
                "kind": {
                  "enum": [
                    "view"
                  ]
                },
                "object": {
                  "minimum": 0,
                  "type": "integer"
                }
              },
              "required": [
                "object",
                "kind",
                "items"
              ],
              "type": "object"
            },
            "type": "array"
          },
          "size_mm": {
            "items": {
              "type": "number"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "size_mm",
          "groups"
        ],
        "type": "object"
      },
      "ViewResult": {
        "description": "The view's basis as resolved: its name when it has one, the line of sight and the paper axes.",
        "properties": {
          "direction": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "named": {
            "type": [
              "string",
              "null"
            ]
          },
          "origin": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "x": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "y": {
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
          "direction",
          "x",
          "y",
          "origin"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.view.snapshot` returns.",
    "properties": {
      "boundary_mm": {
        "$ref": "#/$defs/BoxResult",
        "description": "The view's box on the sheet: `position_mm` at its centre, the extents at the scale."
      },
      "extents": {
        "$ref": "#/$defs/ExtentsResult"
      },
      "lines": {
        "description": "Each placed source's lines, in placement order, then edges before silhouettes.",
        "items": {
          "$ref": "#/$defs/LineResult"
        },
        "type": "array"
      },
      "measurements": {
        "description": "What `measure` asked for, in its order.",
        "items": {
          "$ref": "#/$defs/MeasurementResult"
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
      "picture": {
        "anyOf": [
          {
            "$ref": "#/$defs/PictureResult"
          },
          {
            "type": "null"
          }
        ],
        "description": "The view's picture, when something in it is shaded."
      },
      "position_mm": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      },
      "reference_style": {
        "type": "string"
      },
      "scale": {
        "$ref": "#/$defs/ScaleResult"
      },
      "scene": {
        "anyOf": [
          {
            "$ref": "#/$defs/ViewPaperScene"
          },
          {
            "type": "null"
          }
        ],
        "description": "With `scene: true`: the lines as a paper scene of the sheet."
      },
      "sheet": {
        "$ref": "#/$defs/SnapshotSheet",
        "description": "The sheet the view is placed on, its defaults filled in."
      },
      "source": {
        "$ref": "#/$defs/SourceResult"
      },
      "stats": {
        "$ref": "#/$defs/LinesStatsResult"
      },
      "status": {
        "$ref": "#/$defs/LinesStatusResult"
      },
      "threads": {
        "description": "Each cosmetic thread's lines, in placement order: drawn by ISO 6410's convention where the\nview drew the thread's crest, and seen where that crest is seen.",
        "items": {
          "$ref": "#/$defs/ThreadResult"
        },
        "type": "array"
      },
      "view": {
        "$ref": "#/$defs/ViewResult"
      },
      "visual_style": {
        "type": "string"
      }
    },
    "required": [
      "view",
      "scale",
      "position_mm",
      "sheet",
      "visual_style",
      "reference_style",
      "extents",
      "boundary_mm",
      "lines",
      "threads",
      "status",
      "stats",
      "source"
    ],
    "title": "SnapshotResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
