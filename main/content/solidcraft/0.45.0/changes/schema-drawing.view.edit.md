{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.view.edit — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.view.edit.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.view.edit.md)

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
      "DrawingViewId": {
        "description": "A view's id: 13 characters of lowercase Crockford base32.",
        "pattern": "^[0-9a-hjkmnp-tv-z]{13}$",
        "type": "string"
      },
      "LabelSet": {
        "additionalProperties": false,
        "description": "The parts of a view's label `drawing.view.edit` changes, each only when given (#13044).",
        "properties": {
          "letter": {
            "default": null,
            "description": "Its letter: one to three capitals, one no other view of the drawing holds.",
            "type": "string"
          },
          "name": {
            "default": null,
            "description": "A name under its letter's line; \"\" for none.",
            "type": "string"
          },
          "offset": {
            "default": null,
            "description": "Where its middle sits from the view's centre, in paper millimetres; null puts it back above the view.",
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
          "scale_words": {
            "default": null,
            "description": "The words before its scale (`SCALE`).",
            "type": "string"
          },
          "show_letter": {
            "default": null,
            "type": "boolean"
          },
          "show_scale": {
            "default": null,
            "description": "Its scale, shown when it isn't its sheet's.",
            "type": "boolean"
          },
          "shown": {
            "default": null,
            "description": "Whether it is drawn at all: false takes it off the sheet, and the view keeps its letter.",
            "type": "boolean"
          },
          "words": {
            "default": null,
            "description": "The words before its letter (`VIEW`); \"\" for the letter alone.",
            "type": "string"
          }
        },
        "type": "object"
      },
      "LineGroup": {
        "description": "An ISO 128 line group, by its wide line in millimetres.",
        "enum": [
          "0.25",
          "0.35",
          "0.5",
          "0.7",
          "1",
          "1.4",
          "2"
        ],
        "type": "string"
      },
      "PlaceParam": {
        "description": "Where a saved view's centre sits on its sheet, in paper millimetres.",
        "oneOf": [
          {
            "additionalProperties": false,
            "description": "At this point of the sheet, from its lower-left corner.",
            "properties": {
              "at": {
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
              "at"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "Lined up with its parent, this far along the free axis (a projected view only).",
            "properties": {
              "aligned": {
                "format": "double",
                "type": "number"
              }
            },
            "required": [
              "aligned"
            ],
            "type": "object"
          }
        ]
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
      "ViewSet": {
        "additionalProperties": false,
        "description": "The settings `drawing.view.edit` changes, each only when given. For the eight that can follow\nthe view's parent, `null` means follow it (a base view's scale can't: it has no parent; a base\nview's line group follows its sheet's, then its drawing's).",
        "properties": {
          "configuration": {
            "anyOf": [
              {
                "$ref": "#/$defs/ViewConfiguration"
              },
              {
                "type": "null"
              }
            ],
            "description": "The configuration of the design it draws."
          },
          "exploded": {
            "anyOf": [
              {
                "$ref": "#/$defs/ViewExploded"
              },
              {
                "type": "null"
              }
            ],
            "description": "The state of the assembly it draws."
          },
          "hide": {
            "default": null,
            "description": "Occurrence paths it leaves out, with everything under them.",
            "items": {
              "items": {
                "format": "uint64",
                "minimum": 0,
                "type": "integer"
              },
              "type": "array"
            },
            "type": [
              "array",
              "null"
            ]
          },
          "label": {
            "$ref": "#/$defs/LabelSet",
            "description": "Its label's parts (a view placed apart from its projection place has one)."
          },
          "line_group": {
            "anyOf": [
              {
                "$ref": "#/$defs/LineGroup"
              },
              {
                "type": "null"
              }
            ],
            "description": "The line group its lines and dimensions are drawn in."
          },
          "linked": {
            "default": null,
            "description": "A projected view's display settings (styles, reference parts, tangent edges, line group) all following\nits parent (true), or all its own, at the values they have now (false).",
            "type": "boolean"
          },
          "place": {
            "$ref": "#/$defs/PlaceParam",
            "default": null
          },
          "pose": {
            "anyOf": [
              {
                "$ref": "#/$defs/ViewPose"
              },
              {
                "type": "null"
              }
            ],
            "description": "The position of its assembly it draws."
          },
          "reference_hides_model": {
            "default": null,
            "type": [
              "boolean",
              "null"
            ]
          },
          "reference_shown_percent": {
            "default": null,
            "description": "How far the view's boundary grows from the model's box towards the box that also holds its\nreference parts, each side on its own: 0 to 100.",
            "format": "double",
            "type": "number"
          },
          "reference_style": {
            "anyOf": [
              {
                "$ref": "#/$defs/VisualStyle"
              },
              {
                "type": "null"
              }
            ]
          },
          "scale": {
            "anyOf": [
              {
                "$ref": "#/$defs/DrawingScale"
              },
              {
                "type": "null"
              }
            ]
          },
          "source": {
            "anyOf": [
              {
                "$ref": "#/$defs/SourceParam"
              },
              {
                "type": "null"
              }
            ],
            "description": "The occurrence subtrees it draws."
          },
          "tangent_edges": {
            "anyOf": [
              {
                "$ref": "#/$defs/TangentEdges"
              },
              {
                "type": "null"
              }
            ]
          },
          "view": {
            "$ref": "#/$defs/DrawingView",
            "description": "A base view's direction."
          },
          "visual_style": {
            "anyOf": [
              {
                "$ref": "#/$defs/VisualStyle"
              },
              {
                "type": "null"
              }
            ]
          }
        },
        "type": "object"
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
    "description": "What `drawing.view.edit` takes: the view, and what to change.",
    "properties": {
      "set": {
        "$ref": "#/$defs/ViewSet"
      },
      "view": {
        "$ref": "#/$defs/DrawingViewId"
      }
    },
    "required": [
      "view",
      "set"
    ],
    "title": "EditParams",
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.view.edit` returns.",
    "properties": {
      "changed": {
        "description": "The fields the edit changed.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "followers": {
        "description": "The other views whose resolved settings changed with it: the views projected from it.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "outside": {
        "description": "It and the views lined up with it, when the edit moved it or changed its size and their\nboundary leaves the sheet's drawing space or lies over its title block; none is moved back in.",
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
      "view": {
        "type": "string"
      }
    },
    "required": [
      "view",
      "changed",
      "followers"
    ],
    "title": "EditResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
