{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "drawing.scene — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-drawing.scene.html"
}

**Added** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Current command](../commands/drawing.scene.md)

## Native metadata

```json
{
  "input": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Draw one sheet of the open drawing. Read-only.",
    "properties": {
      "sheet": {
        "description": "The sheet, by id or name.",
        "type": "string"
      }
    },
    "required": [
      "sheet"
    ],
    "title": "SheetSceneParams",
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
      "SheetObjectResult": {
        "description": "Where one object of the scene sits on paper: the box round what it draws, along its lines' paths\n(with no lines, its boundary), and a view's boundary.",
        "properties": {
          "boundary_mm": {
            "anyOf": [
              {
                "$ref": "#/$defs/BoxResult"
              },
              {
                "type": "null"
              }
            ]
          },
          "bounds_mm": {
            "$ref": "#/$defs/BoxResult"
          },
          "kind": {
            "type": "string"
          },
          "object": {
            "type": "string"
          }
        },
        "required": [
          "object",
          "kind",
          "bounds_mm"
        ],
        "type": "object"
      },
      "SheetPaperScene": {
        "additionalProperties": false,
        "properties": {
          "fonts": {
            "items": {
              "additionalProperties": false,
              "properties": {
                "embed": {
                  "enum": [
                    "subset",
                    "whole",
                    "outlines"
                  ]
                },
                "face": {
                  "type": "integer"
                },
                "family": {
                  "type": "string"
                },
                "glyphs": {
                  "additionalProperties": {
                    "additionalProperties": false,
                    "properties": {
                      "advance": {
                        "type": "integer"
                      },
                      "outline": {
                        "items": {
                          "additionalProperties": false,
                          "properties": {
                            "segs": {
                              "items": {
                                "$ref": "#/$defs/SheetPaperSegment"
                              },
                              "type": "array"
                            }
                          },
                          "required": [
                            "segs"
                          ],
                          "type": "object"
                        },
                        "type": "array"
                      }
                    },
                    "required": [
                      "advance",
                      "outline"
                    ],
                    "type": "object"
                  },
                  "type": "object"
                },
                "id": {
                  "items": {
                    "maximum": 255,
                    "minimum": 0,
                    "type": "integer"
                  },
                  "maxItems": 32,
                  "minItems": 32,
                  "type": "array"
                },
                "metrics": {
                  "additionalProperties": false,
                  "properties": {
                    "ascent": {
                      "type": "integer"
                    },
                    "bbox": {
                      "items": {
                        "type": "integer"
                      },
                      "maxItems": 4,
                      "minItems": 4,
                      "type": "array"
                    },
                    "cap_height": {
                      "type": "integer"
                    },
                    "descent": {
                      "type": "integer"
                    },
                    "flags": {
                      "additionalProperties": false,
                      "properties": {
                        "fixed_pitch": {
                          "type": "boolean"
                        },
                        "italic": {
                          "type": "boolean"
                        },
                        "serif": {
                          "type": "boolean"
                        },
                        "symbolic": {
                          "type": "boolean"
                        }
                      },
                      "required": [
                        "fixed_pitch",
                        "serif",
                        "italic",
                        "symbolic"
                      ],
                      "type": "object"
                    },
                    "italic_angle": {
                      "type": "number"
                    },
                    "stem_v": {
                      "type": "integer"
                    }
                  },
                  "required": [
                    "ascent",
                    "descent",
                    "cap_height",
                    "bbox",
                    "italic_angle",
                    "flags",
                    "stem_v"
                  ],
                  "type": "object"
                },
                "num_glyphs": {
                  "type": "integer"
                },
                "postscript_name": {
                  "type": "string"
                },
                "units_per_em": {
                  "type": "integer"
                }
              },
              "required": [
                "id",
                "face",
                "postscript_name",
                "family",
                "embed",
                "num_glyphs",
                "units_per_em",
                "metrics",
                "glyphs"
              ],
              "type": "object"
            },
            "type": "array"
          },
          "groups": {
            "items": {
              "additionalProperties": false,
              "properties": {
                "items": {
                  "items": {
                    "anyOf": [
                      {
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
                              "$ref": "#/$defs/SheetPaperSegment"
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
                      {
                        "additionalProperties": false,
                        "properties": {
                          "kind": {
                            "const": "fill"
                          },
                          "region": {
                            "additionalProperties": false,
                            "properties": {
                              "holes": {
                                "items": {
                                  "additionalProperties": false,
                                  "properties": {
                                    "segs": {
                                      "items": {
                                        "$ref": "#/$defs/SheetPaperSegment"
                                      },
                                      "type": "array"
                                    }
                                  },
                                  "required": [
                                    "segs"
                                  ],
                                  "type": "object"
                                },
                                "type": "array"
                              },
                              "outer": {
                                "additionalProperties": false,
                                "properties": {
                                  "segs": {
                                    "items": {
                                      "$ref": "#/$defs/SheetPaperSegment"
                                    },
                                    "type": "array"
                                  }
                                },
                                "required": [
                                  "segs"
                                ],
                                "type": "object"
                              }
                            },
                            "required": [
                              "outer",
                              "holes"
                            ],
                            "type": "object"
                          }
                        },
                        "required": [
                          "kind",
                          "region"
                        ],
                        "type": "object"
                      },
                      {
                        "additionalProperties": false,
                        "properties": {
                          "kind": {
                            "const": "picture"
                          },
                          "opacity": {
                            "type": "number"
                          },
                          "rect": {
                            "additionalProperties": false,
                            "properties": {
                              "max": {
                                "items": {
                                  "type": "number"
                                },
                                "maxItems": 2,
                                "minItems": 2,
                                "type": "array"
                              },
                              "min": {
                                "items": {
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
                          "source": {
                            "minimum": 0,
                            "type": "integer"
                          }
                        },
                        "required": [
                          "kind",
                          "source",
                          "rect",
                          "opacity"
                        ],
                        "type": "object"
                      },
                      {
                        "additionalProperties": false,
                        "properties": {
                          "angle": {
                            "type": "number"
                          },
                          "clusters": {
                            "items": {
                              "additionalProperties": false,
                              "properties": {
                                "glyphs": {
                                  "additionalProperties": false,
                                  "properties": {
                                    "end": {
                                      "minimum": 0,
                                      "type": "integer"
                                    },
                                    "start": {
                                      "minimum": 0,
                                      "type": "integer"
                                    }
                                  },
                                  "required": [
                                    "start",
                                    "end"
                                  ],
                                  "type": "object"
                                },
                                "text": {
                                  "additionalProperties": false,
                                  "properties": {
                                    "end": {
                                      "minimum": 0,
                                      "type": "integer"
                                    },
                                    "start": {
                                      "minimum": 0,
                                      "type": "integer"
                                    }
                                  },
                                  "required": [
                                    "start",
                                    "end"
                                  ],
                                  "type": "object"
                                }
                              },
                              "required": [
                                "glyphs",
                                "text"
                              ],
                              "type": "object"
                            },
                            "type": "array"
                          },
                          "font": {
                            "items": {
                              "maximum": 255,
                              "minimum": 0,
                              "type": "integer"
                            },
                            "maxItems": 32,
                            "minItems": 32,
                            "type": "array"
                          },
                          "glyphs": {
                            "items": {
                              "additionalProperties": false,
                              "properties": {
                                "advance": {
                                  "type": "number"
                                },
                                "id": {
                                  "minimum": 0,
                                  "type": "integer"
                                },
                                "rise": {
                                  "type": "number"
                                },
                                "x": {
                                  "type": "number"
                                }
                              },
                              "required": [
                                "id",
                                "x",
                                "rise",
                                "advance"
                              ],
                              "type": "object"
                            },
                            "type": "array"
                          },
                          "kind": {
                            "const": "text"
                          },
                          "origin": {
                            "items": {
                              "type": "number"
                            },
                            "maxItems": 2,
                            "minItems": 2,
                            "type": "array"
                          },
                          "rtl": {
                            "type": "boolean"
                          },
                          "scale": {
                            "type": "number"
                          },
                          "slant": {
                            "type": "number"
                          },
                          "text": {
                            "type": "string"
                          }
                        },
                        "required": [
                          "kind",
                          "font",
                          "scale",
                          "origin",
                          "angle",
                          "slant",
                          "glyphs",
                          "text",
                          "clusters",
                          "rtl"
                        ],
                        "type": "object"
                      }
                    ]
                  },
                  "type": "array"
                },
                "kind": {
                  "enum": [
                    "drawing_border",
                    "sheet_image",
                    "view",
                    "dimension",
                    "note",
                    "view_label",
                    "balloon",
                    "parts_list",
                    "revision_table",
                    "fill",
                    "sketch",
                    "revision_tag",
                    "title_block"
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
      "SheetPaperSegment": {
        "anyOf": [
          {
            "$ref": "#/$defs/PaperSegment"
          },
          {
            "additionalProperties": false,
            "properties": {
              "p0": {
                "items": {
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "p1": {
                "items": {
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "p2": {
                "items": {
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "p3": {
                "items": {
                  "type": "number"
                },
                "maxItems": 2,
                "minItems": 2,
                "type": "array"
              },
              "type": {
                "const": "cubic"
              }
            },
            "required": [
              "type",
              "p0",
              "p1",
              "p2",
              "p3"
            ],
            "type": "object"
          },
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
              "apex": {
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
                "const": "conic"
              },
              "w": {
                "exclusiveMinimum": 0,
                "type": "number"
              }
            },
            "required": [
              "type",
              "a",
              "apex",
              "b",
              "w"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "n": {
                "maximum": 9,
                "minimum": 4,
                "type": "integer"
              },
              "p": {
                "items": {
                  "items": {
                    "type": "number"
                  },
                  "maxItems": 2,
                  "minItems": 2,
                  "type": "array"
                },
                "maxItems": 10,
                "minItems": 10,
                "type": "array"
              },
              "type": {
                "const": "bezier"
              }
            },
            "required": [
              "type",
              "n",
              "p"
            ],
            "type": "object"
          }
        ]
      },
      "SheetSceneBalloon": {
        "description": "One balloon of a view on the sheet: where the edge its arrow ends on stands with the model, in\n`drawing.dimension.inspect`'s words; what it reads of its parts list, in\n`drawing.balloon.inspect`'s words, and its number when it has one; and whether it is in the scene,\nwith why not, or what of it is left out.",
        "properties": {
          "balloon": {
            "type": "string"
          },
          "drawn": {
            "type": "boolean"
          },
          "item": {
            "type": [
              "string",
              "null"
            ]
          },
          "row_status": {
            "description": "`ok`, `no_list`, `not_found`, `reference`, `no_row` or `unread` (its list's design can't be read).",
            "type": "string"
          },
          "status": {
            "type": "string"
          },
          "view": {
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
          "balloon",
          "view",
          "status",
          "row_status",
          "drawn"
        ],
        "type": "object"
      },
      "SheetSceneDimension": {
        "description": "One dimension of a view on the sheet: where it stands with the model, in\n`drawing.dimension.inspect`'s words, and whether its lines are in the scene, with why not.",
        "properties": {
          "dimension": {
            "type": "string"
          },
          "drawn": {
            "type": "boolean"
          },
          "status": {
            "type": "string"
          },
          "view": {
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
          "dimension",
          "view",
          "status",
          "drawn"
        ],
        "type": "object"
      },
      "SheetSceneFill": {
        "additionalProperties": false,
        "description": "A fill retains its saved last region when its exact boundary is lost.\nFailed expansion draws nothing. Both conditions prevent export.",
        "properties": {
          "fill": {
            "type": "string"
          },
          "reason": {
            "type": [
              "string",
              "null"
            ]
          },
          "sketch": {
            "type": "string"
          },
          "status": {
            "enum": [
              "drawn",
              "lost_boundary",
              "failed"
            ],
            "type": "string"
          }
        },
        "required": [
          "fill",
          "sketch",
          "status"
        ],
        "type": "object"
      },
      "SheetSceneHatch": {
        "description": "One body's hatching in a section view: its lines' angle on paper (45 or 135 degrees) and\nspacing, or painted solid when its cut faces are too thin to hatch.",
        "properties": {
          "angle_deg": {
            "format": "double",
            "type": "number"
          },
          "body": {
            "type": "string"
          },
          "filled": {
            "type": "boolean"
          },
          "spacing_mm": {
            "format": "double",
            "type": "number"
          },
          "strokes": {
            "description": "How many hatch lines it drew: none when it is filled.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "body",
          "angle_deg",
          "spacing_mm",
          "filled",
          "strokes"
        ],
        "type": "object"
      },
      "SheetSceneLabel": {
        "description": "A view's label on the sheet: whether it is in the scene, with why not, or why its text is left out.",
        "properties": {
          "drawn": {
            "type": "boolean"
          },
          "why": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "drawn"
        ],
        "type": "object"
      },
      "SheetSceneNote": {
        "description": "One note of the sheet: on a view (or what it shows) or on the sheet itself; where what it points\nat stands with the model, in `drawing.dimension.inspect`'s words (ok when it points at nothing);\nand whether it is in the scene, with why not, or what of it is left out.",
        "properties": {
          "drawn": {
            "type": "boolean"
          },
          "note": {
            "type": "string"
          },
          "status": {
            "type": "string"
          },
          "view": {
            "description": "The view it moves with; none for a note on the sheet.",
            "type": [
              "string",
              "null"
            ]
          },
          "why": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "note",
          "status",
          "drawn"
        ],
        "type": "object"
      },
      "SheetSceneSketch": {
        "additionalProperties": false,
        "description": "One sheet sketch, in id order. `drawn` admits exact scene geometry; a selected writer can\nstill refuse that geometry. A failed sketch draws nothing and reports why.",
        "properties": {
          "reason": {
            "type": [
              "string",
              "null"
            ]
          },
          "sketch": {
            "type": "string"
          },
          "status": {
            "enum": [
              "drawn",
              "failed"
            ],
            "type": "string"
          }
        },
        "required": [
          "sketch",
          "status"
        ],
        "type": "object"
      },
      "SheetSceneTable": {
        "description": "One table on the sheet: `ok`, or `failed` when it can't be read or laid out, and whether its lines\nare in the scene, with why not. The rest of the sheet still draws.",
        "properties": {
          "drawn": {
            "type": "boolean"
          },
          "status": {
            "type": "string"
          },
          "table": {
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
          "table",
          "status",
          "drawn"
        ],
        "type": "object"
      },
      "SheetSceneTag": {
        "description": "One revision tag on the sheet: whether it is in the scene, with why not, or why its text is left out.",
        "properties": {
          "drawn": {
            "type": "boolean"
          },
          "tag": {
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
          "tag",
          "drawn"
        ],
        "type": "object"
      },
      "SheetSceneView": {
        "description": "One view on the sheet: `drawn`, `placeholder` (nothing to measure, so no lines) or `failed`,\nwith why. A drawn view can say why too, as a note does: its position names joints that are gone.",
        "properties": {
          "hatches": {
            "description": "A section view's hatching, one entry per body it cut, in the order the view shows them.",
            "items": {
              "$ref": "#/$defs/SheetSceneHatch"
            },
            "type": "array"
          },
          "label": {
            "anyOf": [
              {
                "$ref": "#/$defs/SheetSceneLabel"
              },
              {
                "type": "null"
              }
            ],
            "description": "Its label, when it draws one (a view placed apart from its projection place)."
          },
          "reason": {
            "type": [
              "string",
              "null"
            ]
          },
          "stats": {
            "anyOf": [
              {
                "$ref": "#/$defs/LinesStatsResult"
              },
              {
                "type": "null"
              }
            ],
            "description": "What working out its lines cost, when they were."
          },
          "status": {
            "type": "string"
          },
          "view": {
            "type": "string"
          }
        },
        "required": [
          "view",
          "status"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `drawing.scene` returns.",
    "properties": {
      "balloons": {
        "description": "Each balloon of a view on the sheet, by view and id.",
        "items": {
          "$ref": "#/$defs/SheetSceneBalloon"
        },
        "type": "array"
      },
      "dimensions": {
        "description": "Each dimension of a view on the sheet, by view and id.",
        "items": {
          "$ref": "#/$defs/SheetSceneDimension"
        },
        "type": "array"
      },
      "fills": {
        "description": "Each authored fill, separately from the owning sketches and views.",
        "items": {
          "$ref": "#/$defs/SheetSceneFill"
        },
        "type": "array"
      },
      "notes": {
        "description": "Each note of a view on the sheet, by view and id, then each note on the sheet, by id.",
        "items": {
          "$ref": "#/$defs/SheetSceneNote"
        },
        "type": "array"
      },
      "objects": {
        "description": "The sheet's border, then each view on it, then each dimension, note, balloon, table and sketch drawn, in paint order:\neach that is on paper. What draws nothing and has no boundary isn't one.",
        "items": {
          "$ref": "#/$defs/SheetObjectResult"
        },
        "type": "array"
      },
      "out_of_date": {
        "description": "The views, dimensions, notes, balloons and sketches a deferred drawing shows as they last were.",
        "items": {
          "type": "string"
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
      "scene": {
        "$ref": "#/$defs/SheetPaperScene"
      },
      "sheet": {
        "type": "string"
      },
      "sketches": {
        "description": "Each sheet sketch on the sheet, in id order.",
        "items": {
          "$ref": "#/$defs/SheetSceneSketch"
        },
        "type": "array"
      },
      "tables": {
        "description": "Each table on the sheet, by id.",
        "items": {
          "$ref": "#/$defs/SheetSceneTable"
        },
        "type": "array"
      },
      "tags": {
        "description": "Each revision tag on the sheet, in the drawing's order.",
        "items": {
          "$ref": "#/$defs/SheetSceneTag"
        },
        "type": "array"
      },
      "views": {
        "description": "Each view on the sheet, in id order.",
        "items": {
          "$ref": "#/$defs/SheetSceneView"
        },
        "type": "array"
      }
    },
    "required": [
      "sheet",
      "scene",
      "views",
      "objects",
      "dimensions",
      "tables",
      "sketches",
      "fills"
    ],
    "title": "SheetSceneResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
