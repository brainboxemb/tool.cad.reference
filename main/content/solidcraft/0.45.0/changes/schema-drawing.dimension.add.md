{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.dimension.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.dimension.add.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.dimension.add.md)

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
        "description": "A view's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      },
      "KindParam": {
        "description": "What a dimension measures, as `drawing.dimension.add` takes it: the saved record's kinds, with\npicks for its names.",
        "oneOf": [
          {
            "additionalProperties": false,
            "description": "The distance between two corners.",
            "properties": {
              "linear": {
                "additionalProperties": false,
                "properties": {
                  "a": {
                    "$ref": "#/$defs/DrawingDimensionCorner"
                  },
                  "b": {
                    "$ref": "#/$defs/DrawingDimensionCorner"
                  },
                  "direction": {
                    "description": "`aligned` (the default), `horizontal`, `vertical` or `{along: [x, y]}` on the view."
                  },
                  "reading": {
                    "description": "`projected` (the default) or `true` (measured aligned).",
                    "type": "string"
                  }
                },
                "required": [
                  "a",
                  "b"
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
            "description": "A straight edge's length.",
            "properties": {
              "length": {
                "additionalProperties": false,
                "properties": {
                  "direction": true,
                  "edge": {
                    "$ref": "#/$defs/DrawingDimensionEdge"
                  },
                  "reading": {
                    "type": "string"
                  }
                },
                "required": [
                  "edge"
                ],
                "type": "object"
              }
            },
            "required": [
              "length"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "The angle between two straight edges' lines.",
            "properties": {
              "angle": {
                "additionalProperties": false,
                "properties": {
                  "a": {
                    "$ref": "#/$defs/DrawingDimensionEdge"
                  },
                  "b": {
                    "$ref": "#/$defs/DrawingDimensionEdge"
                  },
                  "other_side": {
                    "default": false,
                    "description": "π minus the smaller angle.",
                    "type": "boolean"
                  },
                  "reading": {
                    "type": "string"
                  }
                },
                "required": [
                  "a",
                  "b"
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
            "description": "A circle's or an arc's radius, on a view that sees it face on.",
            "properties": {
              "radial": {
                "additionalProperties": false,
                "properties": {
                  "diameter": {
                    "description": "Its diameter instead. By default, for a whole circle or an arc of half a turn or more.",
                    "type": "boolean"
                  },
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
              "radial"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "A whole cylinder's diameter between its two silhouettes, on a view that doesn't look along\nits axis.",
            "properties": {
              "cylinder": {
                "additionalProperties": false,
                "properties": {
                  "face": {
                    "$ref": "#/$defs/DrawingDimensionFace",
                    "description": "A face on the cylinder."
                  }
                },
                "required": [
                  "face"
                ],
                "type": "object"
              }
            },
            "required": [
              "cylinder"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "A sphere's size, on any view: SØ when the body's faces on it are the whole sphere, else SR\non the arc of its outline in the view that is on them.",
            "properties": {
              "sphere": {
                "additionalProperties": false,
                "properties": {
                  "face": {
                    "$ref": "#/$defs/DrawingDimensionFace",
                    "description": "A face on the sphere."
                  }
                },
                "required": [
                  "face"
                ],
                "type": "object"
              }
            },
            "required": [
              "sphere"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "A cone's included angle between its two silhouettes, on a view that doesn't look along its\naxis; foreshortened unless the view's plane holds the axis.",
            "properties": {
              "cone": {
                "additionalProperties": false,
                "properties": {
                  "face": {
                    "$ref": "#/$defs/DrawingDimensionFace",
                    "description": "A face on the cone."
                  }
                },
                "required": [
                  "face"
                ],
                "type": "object"
              }
            },
            "required": [
              "cone"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "The distance between a silhouette of one cylinder and a silhouette of another, as the view\nshows them; two of one cylinder make its `cylinder` dimension.",
            "properties": {
              "silhouettes": {
                "additionalProperties": false,
                "properties": {
                  "a": {
                    "$ref": "#/$defs/SilhouetteParam"
                  },
                  "b": {
                    "$ref": "#/$defs/SilhouetteParam"
                  },
                  "direction": {
                    "description": "As a linear dimension's; `aligned` (the default) is square to the silhouettes."
                  }
                },
                "required": [
                  "a",
                  "b"
                ],
                "type": "object"
              }
            },
            "required": [
              "silhouettes"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "The distance between two flat, parallel faces, on a view that sees both edge-on.",
            "properties": {
              "faces": {
                "additionalProperties": false,
                "properties": {
                  "a": {
                    "$ref": "#/$defs/DrawingDimensionFace"
                  },
                  "b": {
                    "$ref": "#/$defs/DrawingDimensionFace"
                  },
                  "direction": {
                    "description": "As a linear dimension's; `aligned` (the default) is square to the faces."
                  }
                },
                "required": [
                  "a",
                  "b"
                ],
                "type": "object"
              }
            },
            "required": [
              "faces"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "The distances from each point to the next, in order along one line as the view shows them.",
            "properties": {
              "chain": {
                "additionalProperties": false,
                "properties": {
                  "direction": {
                    "description": "As a linear dimension's; `aligned` (the default) is from the first point to the last."
                  },
                  "points": {
                    "description": "3 to 64 corners.",
                    "items": {
                      "$ref": "#/$defs/DrawingDimensionCorner"
                    },
                    "type": "array"
                  }
                },
                "required": [
                  "points"
                ],
                "type": "object"
              }
            },
            "required": [
              "chain"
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
      "SilhouetteParam": {
        "additionalProperties": false,
        "description": "One of a cylinder's silhouettes to measure from: a face on the cylinder, and which silhouette.",
        "properties": {
          "face": {
            "$ref": "#/$defs/DrawingDimensionFace"
          },
          "side": {
            "description": "`near` (the one nearer the other cylinder on the view) or `far`.",
            "type": "string"
          }
        },
        "required": [
          "face",
          "side"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "What `drawing.dimension.add` takes.",
    "properties": {
      "decimals": {
        "description": "0 to 6.",
        "format": "uint8",
        "maximum": 255,
        "minimum": 0,
        "type": "integer"
      },
      "dry_run": {
        "description": "True to answer what it would add, adding nothing: no id is taken and no undo step made.\nDefault: false.",
        "type": "boolean"
      },
      "kind": {
        "$ref": "#/$defs/KindParam"
      },
      "line_through_mm": {
        "$ref": "#/$defs/Point2",
        "description": "A point its dimension line, arc or leader passes through, as `text_to_mm` and as edit's drag\ntakes it: it sets `offset_mm`, or a radial one's `text`."
      },
      "offset_mm": {
        "description": "The dimension line's distance on paper from what it measures, in millimetres; the sign says\non which side.",
        "format": "double",
        "type": "number"
      },
      "override_text": {
        "description": "Shown instead of the number, which is still worked out.",
        "type": "string"
      },
      "text": {
        "description": "`centred` on the dimension line (the default), or `{at: [x, y]}` on paper from the view's\ncentre."
      },
      "text_to_mm": {
        "$ref": "#/$defs/Point2",
        "description": "Where its text's centre goes, in paper mm from the sheet's lower-left corner, as edit's drag\ntakes it: it sets `offset_mm` and `text`, so the Dimension tool places a new one where the\npointer is."
      },
      "view": {
        "$ref": "#/$defs/DrawingViewId"
      }
    },
    "required": [
      "view",
      "kind"
    ],
    "title": "AddParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "ArrowResult": {
        "description": "An arrowhead of a dimension on its sheet.",
        "properties": {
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
      "DimensionLayoutResult": {
        "description": "Where a dimension's parts sit on its view's sheet, in paper millimetres from the sheet's lower-left\ncorner (the frame of `drawing.scene`): its lines as laid out, before an arrowhead stops one at its\nbase. The ink, a descender included, is in `drawing.scene`'s `objects[].bounds_mm`.",
        "properties": {
          "arrows": {
            "items": {
              "$ref": "#/$defs/ArrowResult"
            },
            "type": "array"
          },
          "dimension_lines": {
            "description": "Lines and arcs from arrow tip to arrow tip, with any run-on to a text outside.",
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
          "extension_lines": {
            "description": "Each from near what it measures to past the dimension line; a chain's shared one once.",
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
          "text_boxes": {
            "description": "Each set text's box, as the arrows fit by (its cap height and measured width): start and end on\nthe line's side, then end and start on the far side, so it reads from its first corner to its\nsecond. A chain has one for each member, from its first point.",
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
              "maxItems": 4,
              "minItems": 4,
              "type": "array"
            },
            "type": "array"
          }
        },
        "required": [
          "extension_lines",
          "dimension_lines",
          "arrows",
          "text_boxes"
        ],
        "type": "object"
      },
      "MemberResult": {
        "description": "One of a chain's members as the model has it now.",
        "properties": {
          "text": {
            "type": "string"
          },
          "value": {
            "description": "Model millimetres.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "value",
          "text"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "A dimension as the model has it now.",
    "properties": {
      "candidates": {
        "description": "What its name finds when ambiguous, or the leads when lost: never taken but by a repair.",
        "items": {
          "$ref": "#/$defs/CandidateResult"
        },
        "type": "array"
      },
      "dimension": {
        "type": "string"
      },
      "dry_run": {
        "description": "`true` for a dry run of `drawing.dimension.add`, which added nothing; left out otherwise.",
        "type": "boolean"
      },
      "exact": {
        "description": "Every name it measures was found by exact history.",
        "type": "boolean"
      },
      "foreshortened": {
        "description": "Whether a measured line leaves the view's plane, so the view shows it shorter.",
        "type": [
          "boolean",
          "null"
        ]
      },
      "last_good": {
        "description": "When it has no value now: the last one it read, kept when the design is saved, as `value` gives it.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "layout": {
        "anyOf": [
          {
            "$ref": "#/$defs/DimensionLayoutResult"
          },
          {
            "type": "null"
          }
        ],
        "description": "Where it sits on its view's sheet now, the model read as it is now; none when it isn't drawn."
      },
      "layout_why": {
        "description": "Why it has no layout, or no box for its text, when `status` doesn't already say it.",
        "type": [
          "string",
          "null"
        ]
      },
      "members": {
        "description": "A chain's members, from its first point to its last.",
        "items": {
          "$ref": "#/$defs/MemberResult"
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
      "record": {
        "description": "The record, as the drawing saves it."
      },
      "status": {
        "description": "`ok`, `overridden`, `ambiguous`, `suppressed`, `failed`, `lost` or `unmeasurable`.",
        "type": "string"
      },
      "text": {
        "description": "What it shows: the text given, else the number in the drawing's units; none for a chain,\nwhich shows its members'.",
        "type": [
          "string",
          "null"
        ]
      },
      "value": {
        "description": "What it reads: model millimetres, or degrees for an angle; a chain's overall.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "view": {
        "type": "string"
      },
      "warnings": {
        "description": "What to know about it: a view edited since to leave out what it points at.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "why": {
        "description": "Why it failed, is lost or is unmeasurable.",
        "type": [
          "string",
          "null"
        ]
      }
    },
    "required": [
      "dimension",
      "view",
      "record",
      "status",
      "exact"
    ],
    "title": "DimensionResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
