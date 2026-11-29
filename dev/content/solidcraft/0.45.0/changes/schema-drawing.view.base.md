{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.view.base — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.view.base.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.view.base.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
      "ViewConfiguration": {
        "description": "Which configuration of the design the view draws: \"active\" (the design's active configuration, as the design is now), or a row of its configuration table by its id (a number, as config.table lists it) or its name (text). \"active\" in any case is the active configuration: choose a row of that name by its id. The view saves the row's id, so a rename keeps it. The design never changes.",
        "oneOf": [
          {
            "type": "string"
          },
          {
            "minimum": 0,
            "type": "integer"
          }
        ]
      },
      "ViewExploded": {
        "description": "Which state of the assembly the view draws: \"assembled\" (as the design places its parts), or one of the design's exploded views by its name or id. \"assembled\" in any case is the assembly: choose an exploded view of that name by its id. The design never changes.",
        "oneOf": [
          {
            "type": "string"
          },
          {
            "minimum": 0,
            "type": "integer"
          }
        ]
      },
      "ViewPose": {
        "description": "The position of its assembly the view draws: \"designed\" (as the design places its parts), some of the design's joints at values of their own, driven as `joint.drive` drives them (limits, closed loops and motion links alike), or a step of one of its motion studies, driven as `motion.play` drives it. A study step follows the study when it changes. The design never changes.",
        "oneOf": [
          {
            "enum": [
              "designed"
            ],
            "type": "string"
          },
          {
            "items": {
              "additionalProperties": false,
              "properties": {
                "joint": {
                  "description": "The joint, by its id or name.",
                  "oneOf": [
                    {
                      "type": "string"
                    },
                    {
                      "minimum": 0,
                      "type": "integer"
                    }
                  ]
                },
                "values": {
                  "description": "Its values in the order `joint.drive` takes them: degrees and millimetres, numbers or expressions.",
                  "items": {
                    "oneOf": [
                      {
                        "type": "number"
                      },
                      {
                        "type": "string"
                      }
                    ]
                  },
                  "maxItems": 6,
                  "minItems": 1,
                  "type": "array"
                }
              },
              "required": [
                "joint",
                "values"
              ],
              "type": "object"
            },
            "maxItems": 64,
            "minItems": 1,
            "type": "array"
          },
          {
            "additionalProperties": false,
            "properties": {
              "step": {
                "description": "A whole step of its timeline, 0 to its steps.",
                "minimum": 0,
                "type": "integer"
              },
              "study": {
                "description": "The motion study, by its id or name.",
                "oneOf": [
                  {
                    "type": "string"
                  },
                  {
                    "minimum": 0,
                    "type": "integer"
                  }
                ]
              }
            },
            "required": [
              "study",
              "step"
            ],
            "type": "object"
          }
        ]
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
    "description": "What `drawing.view.base` takes: the sheet, which way the view looks, its scale and where its\ncentre goes, and each setting it sets itself (a setting left out follows the default).",
    "properties": {
      "configuration": {
        "$ref": "#/$defs/ViewConfiguration",
        "description": "The configuration of the design it draws (the active one when not given)."
      },
      "exploded": {
        "$ref": "#/$defs/ViewExploded",
        "description": "The state of the assembly it draws (assembled when not given)."
      },
      "hide": {
        "description": "Occurrence paths it leaves out, with everything under them (none when not given).",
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
      "pose": {
        "$ref": "#/$defs/ViewPose",
        "description": "The position of its assembly it draws (designed when not given)."
      },
      "position_mm": {
        "$ref": "#/$defs/Point2",
        "description": "Where its centre goes, in paper millimetres from the sheet's lower-left corner (the sheet's\ncentre when not given)."
      },
      "reference_hides_model": {
        "type": "boolean"
      },
      "reference_shown_percent": {
        "description": "How far the view's boundary grows from the model's box towards the box that also holds its\nreference parts, each side on its own: 0 to 100 (0 when not given).",
        "format": "double",
        "type": "number"
      },
      "reference_style": {
        "$ref": "#/$defs/VisualStyle"
      },
      "scale": {
        "$ref": "#/$defs/DrawingScale",
        "description": "Its scale (when not given, the largest preset at which it lies inside the sheet's drawing\nspace, or 1:1 with nothing to measure); saved either way."
      },
      "sheet": {
        "description": "The sheet, by id or name.",
        "type": "string"
      },
      "source": {
        "$ref": "#/$defs/SourceParam",
        "description": "The occurrence subtrees it draws (every body the design places when not given)."
      },
      "tangent_edges": {
        "$ref": "#/$defs/TangentEdges"
      },
      "view": {
        "$ref": "#/$defs/DrawingView",
        "description": "Which way it looks (front when not given)."
      },
      "visual_style": {
        "$ref": "#/$defs/VisualStyle"
      }
    },
    "required": [
      "sheet"
    ],
    "title": "BaseParams",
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
      "OutsideResult": {
        "description": "A view whose boundary leaves its sheet's drawing space, and where it sits.",
        "properties": {
          "boundary_mm": {
            "$ref": "#/$defs/BoxResult"
          },
          "unmeasured": {
            "description": "With nothing to measure, why its boundary is the placeholder's, as `extents.provenance`\nnames it in `drawing.view.inspect`.",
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
          "boundary_mm"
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.view.base`, `drawing.view.projected`, `drawing.view.auxiliary`, `drawing.view.flat` and\n`drawing.view.section` return.",
    "properties": {
      "boundary_mm": {
        "$ref": "#/$defs/BoxResult"
      },
      "letter": {
        "description": "The letter it was given, placed apart from its projection place.",
        "type": [
          "string",
          "null"
        ]
      },
      "outside": {
        "description": "It, when its boundary leaves the sheet's drawing space; it isn't moved back in.",
        "items": {
          "$ref": "#/$defs/OutsideResult"
        },
        "type": "array"
      },
      "param_warnings": {
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "scale": {
        "$ref": "#/$defs/ScaleResult",
        "description": "The scale it draws at: given or fitted for a base or flat pattern view, its parent's for a\nprojected one."
      },
      "sheet": {
        "type": "string"
      },
      "view": {
        "description": "The new view.",
        "type": "string"
      }
    },
    "required": [
      "view",
      "sheet",
      "scale",
      "boundary_mm"
    ],
    "title": "CreateResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
