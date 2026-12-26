{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.living_hinge — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.living_hinge.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/solid.living_hinge.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "AngleExpr": {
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
        "description": "An angle: a number of degrees, or an expression such as \"30 deg\" or \"a / 2\"."
      },
      "FeatureRefList": {
        "anyOf": [
          {
            "description": "A feature by id (a whole number) or by name.",
            "minimum": 0,
            "type": [
              "integer",
              "string"
            ]
          },
          {
            "items": {
              "description": "A feature by id (a whole number) or by name.",
              "minimum": 0,
              "type": [
                "integer",
                "string"
              ]
            },
            "maxItems": 10000,
            "minItems": 0,
            "type": "array"
          }
        ],
        "description": "Upstream feature(s), by id or name, whose live created bodies are dynamically selected."
      },
      "HingeClipParam": {
        "description": "What happens to slots the edges cross.",
        "oneOf": [
          {
            "const": "run_out",
            "description": "Of two neighboring rows, the one whose slot center is nearer the plate's edge runs out\nthrough it; the rest are shortened.",
            "type": "string"
          },
          {
            "const": "shorten",
            "description": "No slot runs out: a solid border along the plate's edge.",
            "type": "string"
          },
          {
            "const": "whole",
            "description": "Only whole slots are cut.",
            "type": "string"
          }
        ]
      },
      "IdOrName": {
        "description": "A feature's id (a number) or its name.",
        "type": [
          "number",
          "string"
        ]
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
      "PointExpr3": {
        "anyOf": [
          {
            "items": {
              "$ref": "#/$defs/LengthExpr"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          {
            "properties": {
              "x": {
                "$ref": "#/$defs/LengthExpr"
              },
              "y": {
                "$ref": "#/$defs/LengthExpr"
              },
              "z": {
                "$ref": "#/$defs/LengthExpr"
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
        "description": "A point: [x, y, z] or {\"x\", \"y\", \"z\"}, each a number in mm or a length expression."
      },
      "Profiles": {
        "anyOf": [
          {
            "pattern": "^[Aa][Ll][Ll]$",
            "type": "string"
          },
          {
            "maximum": 18446744073709551615,
            "minimum": 0,
            "type": "integer"
          },
          {
            "items": {
              "maximum": 18446744073709551615,
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 10000,
            "minItems": 1,
            "type": "array"
          },
          {
            "items": {
              "properties": {
                "point": {
                  "$ref": "#/$defs/Point2"
                }
              },
              "required": [
                "point"
              ],
              "type": "object"
            },
            "maxItems": 10000,
            "minItems": 1,
            "type": "array"
          },
          {
            "items": {
              "anyOf": [
                {
                  "items": {
                    "type": "string"
                  },
                  "minItems": 1,
                  "type": "array"
                },
                {
                  "properties": {
                    "curves": {
                      "anyOf": [
                        {
                          "type": "string"
                        },
                        {
                          "items": {
                            "type": "string"
                          },
                          "minItems": 1,
                          "type": "array"
                        }
                      ]
                    }
                  },
                  "required": [
                    "curves"
                  ],
                  "type": "object"
                },
                {
                  "not": {
                    "required": [
                      "curves"
                    ]
                  },
                  "properties": {
                    "loops": {
                      "items": {
                        "properties": {
                          "curves": {
                            "anyOf": [
                              {
                                "type": "string"
                              },
                              {
                                "items": {
                                  "type": "string"
                                },
                                "minItems": 1,
                                "type": "array"
                              }
                            ]
                          },
                          "outer": {
                            "type": "boolean"
                          }
                        },
                        "required": [
                          "curves"
                        ],
                        "type": "object"
                      },
                      "minItems": 1,
                      "type": "array"
                    }
                  },
                  "required": [
                    "loops"
                  ],
                  "type": "object"
                }
              ]
            },
            "maxItems": 10000,
            "minItems": 1,
            "not": {
              "items": {
                "required": [
                  "point"
                ],
                "type": "object"
              }
            },
            "type": "array"
          },
          {
            "items": {
              "anyOf": [
                {
                  "maximum": 18446744073709551615,
                  "minimum": 0,
                  "type": "integer"
                },
                {
                  "not": {
                    "anyOf": [
                      {
                        "required": [
                          "curves"
                        ]
                      },
                      {
                        "required": [
                          "loops"
                        ]
                      }
                    ]
                  },
                  "properties": {
                    "point": {
                      "$ref": "#/$defs/Point2"
                    }
                  },
                  "required": [
                    "point"
                  ],
                  "type": "object"
                },
                {
                  "items": {
                    "type": "string"
                  },
                  "minItems": 1,
                  "type": "array"
                },
                {
                  "properties": {
                    "curves": {
                      "anyOf": [
                        {
                          "type": "string"
                        },
                        {
                          "items": {
                            "type": "string"
                          },
                          "minItems": 1,
                          "type": "array"
                        }
                      ]
                    }
                  },
                  "required": [
                    "curves"
                  ],
                  "type": "object"
                },
                {
                  "not": {
                    "required": [
                      "curves"
                    ]
                  },
                  "properties": {
                    "loops": {
                      "items": {
                        "properties": {
                          "curves": {
                            "anyOf": [
                              {
                                "type": "string"
                              },
                              {
                                "items": {
                                  "type": "string"
                                },
                                "minItems": 1,
                                "type": "array"
                              }
                            ]
                          },
                          "outer": {
                            "type": "boolean"
                          }
                        },
                        "required": [
                          "curves"
                        ],
                        "type": "object"
                      },
                      "minItems": 1,
                      "type": "array"
                    }
                  },
                  "required": [
                    "loops"
                  ],
                  "type": "object"
                }
              ]
            },
            "maxItems": 10000,
            "minItems": 1,
            "not": {
              "items": {
                "required": [
                  "point"
                ],
                "type": "object"
              }
            },
            "type": "array"
          },
          {
            "anyOf": [
              {
                "properties": {
                  "type": {
                    "enum": [
                      "whole_boundaries"
                    ]
                  }
                },
                "required": [
                  "type"
                ],
                "type": "object"
              },
              {
                "additionalProperties": false,
                "properties": {
                  "type": {
                    "enum": [
                      "drawn_material",
                      "drawn_material_filled"
                    ]
                  }
                },
                "required": [
                  "type"
                ],
                "type": "object"
              },
              {
                "properties": {
                  "links": {
                    "items": {
                      "maxLength": 512,
                      "minLength": 1,
                      "type": "string"
                    },
                    "maxItems": 128,
                    "minItems": 1,
                    "type": "array",
                    "uniqueItems": true
                  },
                  "type": {
                    "enum": [
                      "text_regions"
                    ]
                  }
                },
                "required": [
                  "type",
                  "links"
                ],
                "type": "object"
              },
              {
                "properties": {
                  "links": {
                    "items": {
                      "maxLength": 512,
                      "minLength": 1,
                      "type": "string"
                    },
                    "maxItems": 128,
                    "minItems": 1,
                    "type": "array",
                    "uniqueItems": true
                  },
                  "type": {
                    "enum": [
                      "linked_faces"
                    ]
                  }
                },
                "required": [
                  "type",
                  "links"
                ],
                "type": "object"
              },
              {
                "properties": {
                  "loops": {
                    "description": "At most 65,536 curve entries across all loops.",
                    "items": {
                      "items": {
                        "additionalProperties": false,
                        "properties": {
                          "curve": {
                            "type": "string"
                          },
                          "side": {
                            "enum": [
                              "inside",
                              "outside",
                              "left",
                              "right",
                              "both"
                            ]
                          }
                        },
                        "required": [
                          "curve",
                          "side"
                        ],
                        "type": "object"
                      },
                      "maxItems": 512,
                      "minItems": 1,
                      "type": "array"
                    },
                    "maxItems": 1024,
                    "minItems": 1,
                    "type": "array"
                  },
                  "type": {
                    "enum": [
                      "sided_curves"
                    ]
                  }
                },
                "required": [
                  "type",
                  "loops"
                ],
                "type": "object"
              },
              {
                "not": {
                  "properties": {
                    "type": {
                      "enum": [
                        "whole_boundaries",
                        "drawn_material",
                        "drawn_material_filled"
                      ]
                    }
                  },
                  "required": [
                    "type"
                  ]
                },
                "properties": {
                  "offset_boundaries": {
                    "items": {
                      "maxLength": 512,
                      "minLength": 1,
                      "type": "string"
                    },
                    "maxItems": 128,
                    "minItems": 1,
                    "type": "array",
                    "uniqueItems": true
                  }
                },
                "required": [
                  "offset_boundaries"
                ],
                "type": "object"
              },
              {
                "not": {
                  "required": [
                    "offset_boundaries"
                  ]
                },
                "properties": {
                  "associations": {
                    "items": {
                      "maxLength": 512,
                      "minLength": 1,
                      "type": "string"
                    },
                    "maxItems": 128,
                    "minItems": 1,
                    "type": "array",
                    "uniqueItems": true
                  },
                  "type": {
                    "enum": [
                      "offset_boundaries"
                    ]
                  }
                },
                "required": [
                  "type",
                  "associations"
                ],
                "type": "object"
              }
            ],
            "description": "Internal selections written by the app."
          }
        ],
        "description": "Which sketch profiles to use: \"all\" (every drawn profile, drawn holes filled, letters keeping their counters; any case), an index, or a list of indices, of {\"point\": [x, y]} inside a profile, or of curve selections (a list of curve ids, {\"curves\": [ids]} or {\"loops\": [...]}), or a list mixing those picks, read with the feature's sketch. Picks by index or point are stored by the curves around the profile. Left out, a solid feature takes every drawn profile, a loop inside another its hole, projected edges neither adding nor cutting; where the sketch has such a loop that is usually saved as {\"type\": \"drawn_material_filled\"}, worked out again on every rebuild (a sketch past the size the nesting is worked out within saves \"all\", and whole faces a projection outlines keep their face pick)."
      },
      "StringList": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 10000,
            "type": "array"
          }
        ],
        "description": "A name, or a list of names."
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Cut rows of staggered slots through a plate inside a sketch's closed profiles, so a laser-cut\nplywood, MDF or acrylic plate can bend there. A profile's outer loop is the area; a loop inside\nit is a keep-out no slot crosses. The slots are cut in one operation, a few hundred at most\n(the command help names the limit); a sheet metal body is refused. The faces cut have no\nstable names yet.",
    "properties": {
      "anchor": {
        "$ref": "#/$defs/PointExpr3",
        "description": "A slot of row 0 is centered on this point, projected onto the sketch plane. Default: the\npattern centered on the area."
      },
      "angle": {
        "anyOf": [
          {
            "$ref": "#/$defs/AngleExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The slots' direction, which is the bend axis, from the sketch's X axis. Default: along the\narea's longer side (0 or 90 deg), stored in the feature when it is made."
      },
      "body_name": {
        "default": null,
        "description": "The new body's name.",
        "type": [
          "string",
          "null"
        ]
      },
      "body_names": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "Names for the new bodies, in order."
      },
      "bridge": {
        "$ref": "#/$defs/LengthExpr",
        "description": "The material between two slots in one row, at least 0.001 mm."
      },
      "clip": {
        "anyOf": [
          {
            "$ref": "#/$defs/HingeClipParam"
          },
          {
            "type": "null"
          }
        ],
        "description": "Slots the edges cross. Default: run_out."
      },
      "margin": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The least material between a slot's end and every edge of the area and its keep-outs,\n0 or more. Default: 0."
      },
      "name": {
        "default": null,
        "description": "The feature's name in the timeline.",
        "type": [
          "string",
          "null"
        ]
      },
      "participants": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The bodies taking part, each an existing body or `*`; what that changes depends on the\nfeature."
      },
      "profiles": {
        "$ref": "#/$defs/Profiles",
        "description": "Which of the sketch's profiles hold the area and its keep-outs. Default: every drawn\nprofile, a loop inside another being its keep-out."
      },
      "row_spacing": {
        "$ref": "#/$defs/LengthExpr",
        "description": "Center line to center line between rows: more than `slot_width` by at least 0.001 mm."
      },
      "sketch": {
        "$ref": "#/$defs/IdOrName",
        "description": "The sketch holding the area, by id or name. Default: the active sketch, else the last one."
      },
      "slot_length": {
        "$ref": "#/$defs/LengthExpr",
        "description": "A slot's length tip to tip, as cut: more than `slot_width` by at least 0.001 mm."
      },
      "slot_width": {
        "anyOf": [
          {
            "$ref": "#/$defs/LengthExpr"
          },
          {
            "type": "null"
          }
        ],
        "description": "The cut's width, about a laser's kerf, at least 0.001 mm. Default: 0.2 mm."
      },
      "target_features": {
        "anyOf": [
          {
            "$ref": "#/$defs/FeatureRefList"
          },
          {
            "type": "null"
          }
        ],
        "description": "Upstream features whose live created bodies are dynamically targeted alongside `targets`\n(by feature id or name)."
      },
      "targets": {
        "anyOf": [
          {
            "$ref": "#/$defs/StringList"
          },
          {
            "type": "null"
          }
        ],
        "description": "The plate to cut. Default: the bodies of the active component (or `participants`)."
      }
    },
    "required": [
      "slot_length",
      "bridge",
      "row_spacing"
    ],
    "title": "LivingHingeParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FeatureNotice": {
        "description": "Something a feature's result tells the user without stopping them, with an action to take.",
        "properties": {
          "action": {
            "$ref": "#/$defs/NoticeAction",
            "description": "The command that changes the feature as the notice offers."
          },
          "contact": {
            "description": "How the bodies split off touched the others: `along_edge`, `along_line`, `at_point` or\n`touching` (along a line or at a point their boundaries don't hold).",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "message": {
            "description": "The text to show.",
            "type": "string"
          }
        },
        "required": [
          "message",
          "contact",
          "action"
        ],
        "type": "object"
      },
      "NoticeAction": {
        "description": "A command a notice offers to run.",
        "properties": {
          "command": {
            "description": "The command's id.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "label": {
            "description": "The action's label.",
            "type": "string"
          },
          "params": {
            "description": "Its parameters."
          }
        },
        "required": [
          "label",
          "command",
          "params"
        ],
        "type": "object"
      },
      "PickedEdge": {
        "description": "Where one edge pick of a fillet or chamfer landed.",
        "properties": {
          "body": {
            "description": "The body the edge is on.",
            "type": "string"
          },
          "distance": {
            "description": "The distance from the pick to the edge, in mm; `null` where none is measured (a seam).",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "edge": {
            "description": "The edge's name (as `model.faces` names its faces); empty when it has none.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "index": {
            "description": "The edge's index in its body's edge order (as `body_topology` lists them).",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "pick": {
            "description": "The point picked.",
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
          "pick",
          "body",
          "edge",
          "index",
          "distance"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `solid.living_hinge` returns: the feature, and what its evaluation cut.",
    "properties": {
      "band_width_mm": {
        "description": "The band's width across the rows (mm).",
        "format": "double",
        "type": "number"
      },
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "changed_bodies": {
        "description": "Bodies that were there before and now have other geometry.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "component": {
        "description": "The component a feature made with `operation: new_component`. Left out otherwise.",
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "created_bodies": {
        "description": "The bodies the feature made.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "cut_length_mm": {
        "description": "The slots' center lines, summed (mm).",
        "format": "double",
        "type": "number"
      },
      "error": {
        "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
        "type": [
          "string",
          "null"
        ]
      },
      "feature": {
        "description": "The new feature's id.",
        "format": "uint64",
        "minimum": 0,
        "type": "integer"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "left_out": {
        "description": "Lattice slots that met the material and were left out.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "ms": {
        "description": "How long the feature took to evaluate, in milliseconds; `null` when that is not known (its\nresult was taken from a design file that keeps no times, and not evaluated since).",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "name": {
        "description": "The new feature's name.",
        "type": "string"
      },
      "note": {
        "description": "An informational message: a hole's start moved to the first face, or a cut or intersect\nsplit a body into pieces (each with its volume; the first keeps the body's name, #29302).",
        "type": [
          "string",
          "null"
        ]
      },
      "notice": {
        "anyOf": [
          {
            "$ref": "#/$defs/FeatureNotice"
          },
          {
            "type": "null"
          }
        ],
        "description": "A join that split pieces into bodies of their own because they touch the others only along\nan edge or at a point (its `touching: separate`): what to tell the user, and the edit that\nmakes them one body instead. Left out otherwise, also when the join kept pieces that touch\nnothing in one body."
      },
      "open_area_mm2": {
        "description": "The area the slots open (mm²).",
        "format": "double",
        "type": "number"
      },
      "outline_length_mm": {
        "description": "The slots' outlines, summed (mm).",
        "format": "double",
        "type": "number"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "picks": {
        "description": "A new fillet's or chamfer's edge picks, in the order given: the edge each one took and\nhow far the pick was from it. A pick farther off than a five-hundredth of its body's size\n(at least 0.001 mm) is also named in `warning`. Left out by every other feature.",
        "items": {
          "$ref": "#/$defs/PickedEdge"
        },
        "type": "array"
      },
      "removed_bodies": {
        "description": "Bodies that are gone.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "rows": {
        "description": "Rows holding at least one slot.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "run_out": {
        "description": "Slots that run out through the plate's edge.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "shortened": {
        "description": "Slots shortened by an edge.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "slots": {
        "description": "Slots cut.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "warning": {
        "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
        "type": [
          "string",
          "null"
        ]
      },
      "whole": {
        "description": "Slots cut as the lattice has them.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "feature",
      "name",
      "bodies",
      "created_bodies",
      "changed_bodies",
      "removed_bodies",
      "warning",
      "ms",
      "slots",
      "rows",
      "whole",
      "shortened",
      "run_out",
      "left_out",
      "cut_length_mm",
      "outline_length_mm",
      "open_area_mm2",
      "band_width_mm"
    ],
    "title": "LivingHingeResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
