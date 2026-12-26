{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.loft — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.loft.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.loft.md)

## Input: introduced

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.61.0**

```json
null
```

**0.73.0**

```json
{
  "$defs": {
    "LoftRails": {
      "description": "Guide rails (the command checks how many a loft takes), each {\"sketch\": the sketch its curves are in, \"curves\": its curve ids in order, 1 to 1000 (one id may be given as text)}. A piece of the rail drawn in another sketch is given as {\"sketch\": <sketch>, \"curve\": <id>}; the pieces must meet end to end. Both ends g0.",
      "items": {
        "additionalProperties": false,
        "properties": {
          "curves": {
            "anyOf": [
              {
                "type": "string"
              },
              {
                "items": {
                  "anyOf": [
                    {
                      "type": "string"
                    },
                    {
                      "additionalProperties": false,
                      "properties": {
                        "curve": {
                          "type": "string"
                        },
                        "sketch": {
                          "description": "The sketch the curve is in.",
                          "type": [
                            "number",
                            "string"
                          ]
                        }
                      },
                      "required": [
                        "sketch",
                        "curve"
                      ],
                      "type": "object"
                    }
                  ]
                },
                "maxItems": 1000,
                "minItems": 1,
                "type": "array"
              }
            ]
          },
          "sketch": {
            "$ref": "#/$defs/SketchRef"
          }
        },
        "required": [
          "sketch",
          "curves"
        ],
        "type": "object"
      },
      "minItems": 1,
      "type": "array"
    },
    "NameList": {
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
      "description": "A name, or a list of names (at most 10000)."
    },
    "Operation": {
      "description": "How the feature combines with existing bodies: new, join, cut or intersect. The others are aliases. Matching ignores case, spaces, '_' and '-'.",
      "enum": [
        "new",
        "join",
        "cut",
        "intersect",
        "new_body",
        "newbody",
        "new_component",
        "newcomponent",
        "union",
        "add",
        "subtract",
        "difference",
        "intersection"
      ],
      "type": "string"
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
    "RailFit": {
      "description": "How guide rails reshape the profile: scale (the default) grows and shrinks it evenly with the distance from the path to the rail (between the rails); stretch only across to the rail (between the rails). Matching ignores case.",
      "enum": [
        "scale",
        "stretch"
      ],
      "type": "string"
    },
    "SketchRef": {
      "description": "A sketch's feature id (a number) or its name.",
      "type": [
        "number",
        "string"
      ]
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
    },
    "Touching": {
      "description": "What a join makes of pieces that share no face: separate (the default) makes each piece that touches another only along an edge or at a point a body of its own and keeps pieces that touch nothing in one body; one_body keeps every piece in one body.",
      "enum": [
        "separate",
        "one_body"
      ],
      "type": "string"
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Build a solid through sketch profiles or planar faces in order. A sketch point can close\nan end. The solid can be a new body or can join, cut or intersect existing bodies.",
  "properties": {
    "all_bodies_touched": {
      "description": "With no targets, use every body the loft touches at each rebuild, hidden or visible.",
      "type": "boolean"
    },
    "body": {
      "default": null,
      "description": "For placed bodies, the body whose placement a face point uses when its section names\nnone. By default the frame mapping uses the body at the point.",
      "type": [
        "string",
        "null"
      ]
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
    "centerline": {
      "additionalProperties": false,
      "description": "One chain of lines and tangent arcs meeting the section planes in order. The sections stay square to the chain. Omit for rails, an apex or sections with holes.",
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
              "maxItems": 1000,
              "minItems": 1,
              "type": "array"
            }
          ]
        },
        "sketch": {
          "$ref": "#/$defs/SketchRef"
        }
      },
      "required": [
        "sketch",
        "curves"
      ],
      "type": [
        "object",
        "null"
      ]
    },
    "component_name": {
      "default": null,
      "description": "The new component's name. By default the next available Component1, Component2, …",
      "type": [
        "string",
        "null"
      ]
    },
    "connectors": {
      "description": "Pair points along the walls. Omit for sections with holes, an apex or a centerline.",
      "items": {
        "items": {
          "additionalProperties": false,
          "properties": {
            "at": {
              "description": "The fraction of the curve's own parameter in its drawn direction, 0 at its start and 1 at its end.",
              "maximum": 1,
              "minimum": 0,
              "type": "number"
            },
            "curve": {
              "description": "The id of a curve of the section's sketch.",
              "maxLength": 256,
              "minLength": 1,
              "type": "string"
            }
          },
          "required": [
            "curve",
            "at"
          ],
          "type": "object"
        },
        "maxItems": 50,
        "minItems": 2,
        "type": "array"
      },
      "maxItems": 64,
      "type": [
        "array",
        "null"
      ]
    },
    "continuity": {
      "description": "How the loft meets the straight extrusion of each end section. The default g0 meets it,\ng1 matches the tangent plane, g2 also the curvature and g3 also its rate of change.\nUse g0 with rails, an apex, a centerline, connectors or a change to an end's angle or strength.",
      "items": {
        "pattern": "^\\s*[gG][0-3]\\s*$",
        "type": "string"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "exact_regions": {
      "default": null,
      "description": "Use the exact picked regions, as the dialog does. By default an index or point can\ntake the whole drawn profile when reference geometry splits it into regions.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "face_body": {
      "default": null,
      "description": "Another spelling for the placement hint `body`. Ignored when `body` is present.",
      "type": [
        "string",
        "null"
      ]
    },
    "keep_removed": {
      "default": null,
      "description": "For a cut, keep the material removed from each body as a new body. Defaults to false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "leave": {
      "description": "Set how the loft leaves each end. Omit for rails, an apex or a centerline.",
      "items": {
        "anyOf": [
          {
            "type": "null"
          },
          {
            "additionalProperties": false,
            "properties": {
              "angle": {
                "description": "Degrees the direction the loft leaves the section in turns, positive outwards. Default 0.",
                "maximum": 85,
                "minimum": -85,
                "type": [
                  "number",
                  "null"
                ]
              },
              "strength": {
                "description": "How strongly the loft holds that direction against the loft without it, above 0 and below 3. Default 1.",
                "exclusiveMaximum": 3,
                "exclusiveMinimum": 0,
                "type": [
                  "number",
                  "null"
                ]
              }
            },
            "type": "object"
          }
        ]
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
        "null"
      ]
    },
    "name": {
      "default": null,
      "description": "The feature's name in the timeline.",
      "type": [
        "string",
        "null"
      ]
    },
    "new_component": {
      "default": null,
      "description": "True puts the loft in a new component, as `operation: new_component` does.\nFalse in `timeline.redefine` takes the loft out of the component it started.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "operation": {
      "anyOf": [
        {
          "$ref": "#/$defs/Operation"
        },
        {
          "type": "null"
        }
      ],
      "description": "How the loft combines with bodies. Defaults to a new body."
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
    "rail_fit": {
      "anyOf": [
        {
          "$ref": "#/$defs/RailFit"
        },
        {
          "type": "null"
        }
      ],
      "description": "How one or two rails reshape a section. Defaults to scale. With three or more rails\neach section fits the rails independently of this setting."
    },
    "rails": {
      "anyOf": [
        {
          "$ref": "#/$defs/LoftRails"
        },
        {
          "type": "null"
        }
      ],
      "description": "One to sixteen guide rails meeting each outline in order. Omit for a centerline."
    },
    "sections": {
      "description": "Two to fifty sections in order. Match their hole counts. A sketch point closes an end to a tip and requires sections without holes.",
      "items": {
        "anyOf": [
          {
            "additionalProperties": false,
            "description": "Profiles of a sketch. By default a loop inside another loop makes a hole.",
            "properties": {
              "face": {
                "type": "null"
              },
              "point": {
                "type": "null"
              },
              "profiles": {
                "$ref": "#/$defs/Profiles"
              },
              "sketch": {
                "$ref": "#/$defs/SketchRef"
              },
              "tip": {
                "type": "null"
              }
            },
            "required": [
              "sketch"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "One flat loop of a 3D sketch, as `sketch.inspect` lists them under `profiles_3d`: the loop's own curves in its own plane, with the loops inside it as holes. A section on a sketch with no profile in its own plane and one flat 3D loop takes that loop without this. Not with connectors, end angles or an apex.",
            "properties": {
              "face": {
                "type": "null"
              },
              "point": {
                "type": "null"
              },
              "profiles": {
                "anyOf": [
                  {
                    "type": "null"
                  },
                  {
                    "maxItems": 0,
                    "type": "array"
                  }
                ]
              },
              "profiles_3d": {
                "items": {
                  "minimum": 0,
                  "type": "integer"
                },
                "minItems": 1,
                "type": "array"
              },
              "sketch": {
                "$ref": "#/$defs/SketchRef"
              },
              "tip": {
                "type": "null"
              }
            },
            "required": [
              "sketch",
              "profiles_3d"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "A point of a sketch. The default pointed tip makes an apex. A tangent tip makes a dome and takes no rails.",
            "properties": {
              "face": {
                "type": "null"
              },
              "point": {
                "type": "string"
              },
              "sketch": {
                "$ref": "#/$defs/SketchRef"
              },
              "tip": {
                "pattern": "^([pP][oO][iI][nN][tT][eE][dD]|[tT][aA][nN][gG][eE][nN][tT])$",
                "type": [
                  "string",
                  "null"
                ]
              }
            },
            "required": [
              "sketch",
              "point"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "description": "A point in mm on a planar face. The section follows the face. Name the body if several meet there.",
            "properties": {
              "body": {
                "type": [
                  "string",
                  "null"
                ]
              },
              "face": {
                "$ref": "#/$defs/Point3"
              },
              "sketch": {
                "type": "null"
              },
              "tip": {
                "type": "null"
              }
            },
            "required": [
              "face"
            ],
            "type": "object"
          }
        ]
      },
      "maxItems": 50,
      "minItems": 2,
      "type": "array"
    },
    "targets": {
      "anyOf": [
        {
          "$ref": "#/$defs/NameList"
        },
        {
          "type": "null"
        }
      ],
      "description": "Bodies to join, cut or intersect. These override `participants`. Without either, a join\nuses the first body a section lies on or the visible bodies in the active component."
    },
    "touching": {
      "anyOf": [
        {
          "$ref": "#/$defs/Touching"
        },
        {
          "type": "null"
        }
      ],
      "description": "Whether a join keeps pieces that share no face separate (the default) or in one body."
    }
  },
  "required": [
    "sections"
  ],
  "title": "SolidLoftParams",
  "type": "object"
}
```

## Output: introduced

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.61.0**

```json
null
```

**0.73.0**

```json
{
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
  "description": "What a feature command returns.",
  "properties": {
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
    "warning": {
      "description": "A warning from the evaluation (a Boolean that needed a retry, a reference found again\nelsewhere), or `null`.",
      "type": [
        "string",
        "null"
      ]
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
    "ms"
  ],
  "title": "FeatureResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
