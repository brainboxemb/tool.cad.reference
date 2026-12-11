{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "form.prototype.make_symmetric — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-form.prototype.make_symmetric.html"
}

**Added** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Current command](../commands/form.prototype.make_symmetric.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "Direction3": {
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
        "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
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
      "MirrorKeep": {
        "description": "Which side of the mirror plane keeps its shape.",
        "oneOf": [
          {
            "const": "positive",
            "description": "The side the plane normal points to.",
            "type": "string"
          },
          {
            "const": "negative",
            "description": "The side opposite the plane normal.",
            "type": "string"
          },
          {
            "const": "average",
            "description": "Both sides meet halfway.",
            "type": "string"
          }
        ]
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
                    "$ref": "#/$defs/Direction3"
                  },
                  "y_dir": {
                    "$ref": "#/$defs/Direction3"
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
                    "$ref": "#/$defs/Direction3"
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
      "PlaneOrFace": {
        "anyOf": [
          {
            "anyOf": [
              {
                "required": [
                  "body",
                  "index"
                ]
              },
              {
                "not": {
                  "anyOf": [
                    {
                      "required": [
                        "body"
                      ]
                    },
                    {
                      "required": [
                        "index"
                      ]
                    }
                  ]
                }
              }
            ],
            "properties": {
              "body": {
                "minLength": 1,
                "type": "string"
              },
              "face": {
                "$ref": "#/$defs/Point3"
              },
              "fixed": {
                "type": "boolean"
              },
              "index": {
                "maximum": 18446744073709551615,
                "minimum": 0,
                "type": "integer"
              },
              "path": {
                "items": {
                  "maximum": 18446744073709551615,
                  "minimum": 1,
                  "type": "integer"
                },
                "maxItems": 64,
                "type": "array"
              }
            },
            "required": [
              "face"
            ],
            "type": "object"
          },
          {
            "anyOf": [
              {
                "$ref": "#/$defs/Plane"
              }
            ],
            "not": {
              "required": [
                "face"
              ],
              "type": "object"
            }
          }
        ],
        "description": "A plane, or a planar face of a body {\"face\": [x, y, z] in world coordinates, \"body\"?, \"index\"?, \"path\"?, \"fixed\"?}, which the plane follows as the model changes (\"fixed\": true keeps it where the face is now). \"body\" (the picked body's world name) and \"index\" (the face's index in it) pick the face exactly and go together; \"path\" is the occurrence path of the body's placement, at most 64 ids."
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "properties": {
      "axis": {
        "description": "One of the Form's own mirror planes: 0 (YZ), 1 (XZ), 2 (XY). Give this or `plane`.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "keep": {
        "$ref": "#/$defs/MirrorKeep"
      },
      "plane": {
        "anyOf": [
          {
            "$ref": "#/$defs/PlaneOrFace"
          },
          {
            "type": "null"
          }
        ],
        "description": "Any other plane: an origin plane, a construction plane, {origin?, normal} or a picked\nplanar face {face, body?, index?}."
      },
      "tolerance": {
        "description": "In mm (0.01): the report counts differences larger than this. It changes nothing else.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      }
    },
    "title": "MakeSymmetric",
    "type": "object"
  },
  "output": {
    "$defs": {
      "FinishOptions": {
        "additionalProperties": false,
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "operation": {
            "type": [
              "string",
              "null"
            ]
          },
          "tolerance": {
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
    "properties": {
      "active": {
        "type": "boolean"
      },
      "consumed_features": {
        "items": {
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "edge_creases": true,
      "editing_feature": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "faces": {
        "items": {
          "items": {
            "format": "uint",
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
      "finish_options": {
        "anyOf": [
          {
            "$ref": "#/$defs/FinishOptions"
          },
          {
            "type": "null"
          }
        ]
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "hierarchy": true,
      "imported": true,
      "levels": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "loop_seams": {
        "description": "Logical seam edges created by base cage Insert Loop.",
        "items": {
          "items": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "make_symmetric": {
        "description": "What Make Symmetric did: groups (mirrored pairs), fixed (points on the plane), moved,\nlargest_move, mismatched, deviation."
      },
      "match_report": true,
      "matching": true,
      "parameters": true,
      "parts": {
        "items": true,
        "type": [
          "array",
          "null"
        ]
      },
      "pipe": true,
      "pipe_segments": {
        "items": true,
        "type": [
          "array",
          "null"
        ]
      },
      "placement": true,
      "points": {
        "items": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "type": [
          "array",
          "null"
        ]
      },
      "profile": true,
      "redo": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "repair": {
        "description": "Retained authoring data whose external support needs explicit reattachment (null when\nthere is none).",
        "type": [
          "string",
          "null"
        ]
      },
      "revision": {
        "format": "uint64",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "symmetry": {
        "description": "The Form's own mirror plane through its origin (0 YZ, 1 XZ, 2 XY); null with symmetry off,\nbut also with a mirror about another plane, an offset one included.",
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "symmetry_plane": {
        "description": "The mirror plane whenever the Form is mirrored: {origin, normal} in mm in the editor's\nframe."
      },
      "tool_preview": {
        "type": [
          "boolean",
          "null"
        ]
      },
      "triangles": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "undo": {
        "format": "uint",
        "minimum": 0,
        "type": [
          "integer",
          "null"
        ]
      },
      "vertex_creases": true
    },
    "required": [
      "active"
    ],
    "title": "Reply",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
