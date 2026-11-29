{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "construct.plane.square_to_line — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-construct.plane.square_to_line.html"
}

**Added** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Current command](../commands/construct.plane.square_to_line.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "GeoRef": {
        "anyOf": [
          {
            "properties": {
              "type": {
                "enum": [
                  "point",
                  "datum",
                  "origin",
                  "vertex",
                  "edge",
                  "face",
                  "plane",
                  "world",
                  "axis",
                  "construct_point",
                  "sketch_point",
                  "sketch_curve",
                  "snap"
                ]
              }
            },
            "required": [
              "type"
            ],
            "type": "object"
          },
          {
            "not": {
              "required": [
                "type"
              ]
            },
            "properties": {
              "face": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "face"
            ],
            "type": "object"
          },
          {
            "not": {
              "required": [
                "type"
              ]
            },
            "properties": {
              "edge": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "edge"
            ],
            "type": "object"
          },
          {
            "not": {
              "required": [
                "type"
              ]
            },
            "properties": {
              "vertex": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "vertex"
            ],
            "type": "object"
          },
          {
            "anyOf": [
              {
                "properties": {
                  "point": {
                    "type": "string"
                  }
                },
                "required": [
                  "point"
                ]
              },
              {
                "properties": {
                  "curve": {
                    "type": "string"
                  }
                },
                "required": [
                  "curve"
                ]
              }
            ],
            "not": {
              "anyOf": [
                {
                  "required": [
                    "type"
                  ]
                }
              ]
            },
            "properties": {
              "sketch": {
                "$ref": "#/$defs/SketchRef"
              }
            },
            "required": [
              "sketch"
            ],
            "type": "object"
          },
          {
            "not": {
              "anyOf": [
                {
                  "required": [
                    "type"
                  ]
                },
                {
                  "required": [
                    "sketch"
                  ]
                }
              ]
            },
            "properties": {
              "point": {
                "$ref": "#/$defs/Point3"
              }
            },
            "required": [
              "point"
            ],
            "type": "object"
          },
          {
            "not": {
              "anyOf": [
                {
                  "required": [
                    "type"
                  ]
                },
                {
                  "required": [
                    "sketch"
                  ]
                }
              ]
            },
            "properties": {
              "plane": {
                "$ref": "#/$defs/Plane"
              }
            },
            "required": [
              "plane"
            ],
            "type": "object"
          },
          {
            "not": {
              "anyOf": [
                {
                  "required": [
                    "type"
                  ]
                },
                {
                  "required": [
                    "sketch"
                  ]
                },
                {
                  "required": [
                    "plane"
                  ]
                }
              ]
            },
            "properties": {
              "axis": {
                "type": "string"
              }
            },
            "required": [
              "axis"
            ],
            "type": "object"
          },
          {
            "not": {
              "anyOf": [
                {
                  "required": [
                    "type"
                  ]
                },
                {
                  "required": [
                    "sketch"
                  ]
                },
                {
                  "required": [
                    "plane"
                  ]
                }
              ]
            },
            "properties": {
              "construct_point": {
                "type": "string"
              }
            },
            "required": [
              "construct_point"
            ],
            "type": "object"
          },
          {
            "type": "string"
          }
        ],
        "description": "Geometry to build from, the first of these forms that fits: a reference as saved ({\"type\": …}, as timeline.inspect gives one back); a point in mm on a face, edge or vertex of a body ({\"face\": [x, y, z]}, {\"edge\": …} or {\"vertex\": …}), kept by its persistent name; a sketch's point or curve ({\"sketch\": id or name, \"point\" or \"curve\": its id}); a fixed point {\"point\": [x, y, z]}; a plane {\"plane\": …}; an axis {\"axis\": X, Y, Z or a construction axis's name}; a construction point {\"construct_point\": name}; or a plane's name."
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
      "Plane": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "maximum": 18446744073709551615,
            "minimum": 0,
            "type": "integer"
          },
          {
            "anyOf": [
              {
                "properties": {
                  "x_dir": {
                    "$ref": "#/$defs/Point3"
                  },
                  "y_dir": {
                    "$ref": "#/$defs/Point3"
                  }
                },
                "required": [
                  "x_dir",
                  "y_dir"
                ]
              },
              {
                "properties": {
                  "normal": {
                    "$ref": "#/$defs/Point3"
                  }
                },
                "required": [
                  "normal"
                ]
              }
            ],
            "properties": {
              "origin": {
                "$ref": "#/$defs/PointExpr3"
              }
            },
            "type": "object"
          }
        ],
        "description": "A plane: XY, XZ or YZ (or Top, Front or Right; any case), a construction plane's name or feature id, or an explicit plane {\"origin\"?, \"x_dir\", \"y_dir\"} or {\"origin\"?, \"normal\"}: directions [x, y, z] (two that aren't parallel, or a normal that isn't zero; the two directions win over normal when both are points) and an origin in mm, each coordinate a number or a length expression (default: the origin)."
      },
      "PlaneName": {
        "description": "The plane's name in the timeline: not XY, XZ, YZ, Top, Front or Right (any case, with or without spaces around it), which name the origin planes.",
        "type": "string"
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "Add a construction plane that passes through a point and is square to a line.",
    "properties": {
      "line": {
        "$ref": "#/$defs/GeoRef",
        "description": "The line the new plane is square to: a straight edge, a sketch line, X, Y, Z or a\nconstruction axis (a circular edge or a cylinder, cone or torus face gives its axis)."
      },
      "name": {
        "anyOf": [
          {
            "$ref": "#/$defs/PlaneName"
          },
          {
            "type": "null"
          }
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
        "description": "The bodies taking part, which every feature records; each an existing body or `*`. A\nconstruction feature changes no body, whatever this lists."
      },
      "point": {
        "$ref": "#/$defs/GeoRef",
        "description": "The point the new plane passes through: a vertex, sketch point, construction point or\nfixed point, on the line or off it."
      }
    },
    "required": [
      "line",
      "point"
    ],
    "title": "PlaneSquareToLineParams",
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
            "description": "How the bodies split off touched the others: `along_edge`, `at_point` or `touching` (along\na line or at a point their boundaries don't hold).",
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
      "created_bodies": {
        "description": "The bodies the feature made.",
        "items": {
          "type": "string"
        },
        "type": "array"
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
        "description": "How long the feature took to evaluate, in milliseconds.",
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
}
```

Native metadata comparison only; runtime compatibility is not verified.
