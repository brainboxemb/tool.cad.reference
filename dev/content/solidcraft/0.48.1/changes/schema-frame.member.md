{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "frame.member — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-frame.member.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/frame.member.md)

[Current command](../commands/frame.member.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/CornerParam ` | **Not present** | ` {"description": "How members ending at one point are cut.", "enum": ["auto", "none", "mitre", "butt"], "type": "string"} ` |
| ` /$defs/CornersParam ` | See value pair 2 | See value pair 2 |
| ` /$defs/GeoRef ` | See value pair 3 | See value pair 3 |
| ` /$defs/LengthExpr ` | See value pair 4 | See value pair 4 |
| ` /$defs/MemberGroupParams ` | See value pair 5 | See value pair 5 |
| ` /$defs/MemberGroups ` | **Not present** | ` {"items": {"$ref": "#/$defs/MemberGroupParams"}, "maxItems": 1000, "minItems": 1, "type": "array"} ` |
| ` /$defs/MemberPairParam ` | See value pair 7 | See value pair 7 |
| ` /$defs/MemberPairs ` | **Not present** | `` {"description": "Pairs of points, one member each, from `a` to `b`.", "items": {"$ref": "#/$defs/MemberPairParam"}, "maxItems": 1000, "minItems": 1, "type": "array"} `` |
| ` /$defs/NextPair ` | **Not present** | `` {"description": "The number the next new pair's id takes (`pair<N>`).", "maximum": 4294967295, "minimum": 0, "type": "integer"} `` |
| ` /$defs/Plane ` | See value pair 10 | See value pair 10 |
| ` /$defs/Point3 ` | See value pair 11 | See value pair 11 |
| ` /$defs/PointExpr3 ` | See value pair 12 | See value pair 12 |
| ` /allOf ` | See value pair 13 | See value pair 13 |
| ` /anyOf ` | ` [{"not": {"required": ["profile_sketch"]}, "required": ["profile"]}, {"not": {"required": ["profile"]}, "required": ["profile_sketch"]}] ` | **Not present** |
| ` /description ` | See value pair 15 | See value pair 15 |
| ` /properties/coped ` | See value pair 16 | See value pair 16 |
| ` /properties/corner ` | See value pair 17 | See value pair 17 |
| ` /properties/corners ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/CornersParam"}, {"type": "null"}], "description": "Corners finished their own way, each named by its members' (2 to 1000) line or pair ids."} ` |
| ` /properties/fit_ends ` | **Not present** | ` {"default": null, "description": "Free ends are fitted to the tubes of earlier Frame Members. Default: false.", "type": ["boolean", "null"]} ` |
| ` /properties/flip ` | **Not present** | ` {"default": null, "description": "With a butt: the other member runs through. Default: false.", "type": ["boolean", "null"]} ` |
| ` /properties/gap ` | See value pair 21 | See value pair 21 |
| ` /properties/groups ` | See value pair 22 | See value pair 22 |
| ` /properties/next_pair ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/NextPair"}, {"type": "null"}], "description": "The number the next new pair's id takes, which Edit Feature gives back so that a removed\npair's id is never given again. Default: one past the highest id given."} ` |
| ` /properties/pairs ` | See value pair 24 | See value pair 24 |
| ` /properties/sketch/description ` | ` "The frame sketch, 2D or 3D, by id or name." ` | `` "The frame sketch, 2D or 3D, by id or name. Give it, `pairs` or both." `` |
| ` /required ` | ` ["sketch"] ` | **Not present** |

#### Value pair 2: ` /$defs/CornersParam `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "description": "Corners, crossings and overlaps finished their own way: the 2 to 1000 members that meet there (lines' or pairs' ids), in order (the first runs through, or stays whole), and the corner type. An older script's `corner` reads as `kind`, and its `flip` is saved as today's order with the first two swapped.",
  "items": {
    "anyOf": [
      {
        "not": {
          "required": [
            "corner"
          ]
        },
        "required": [
          "kind"
        ]
      },
      {
        "not": {
          "required": [
            "kind"
          ]
        },
        "required": [
          "corner"
        ]
      }
    ],
    "properties": {
      "corner": {
        "enum": [
          "auto",
          "none",
          "mitre",
          "butt"
        ],
        "type": "string"
      },
      "flip": {
        "type": "boolean"
      },
      "gap": {
        "type": [
          "string",
          "number"
        ]
      },
      "kind": {
        "enum": [
          "auto",
          "none",
          "mitre",
          "butt"
        ],
        "type": "string"
      },
      "members": {
        "items": {
          "anyOf": [
            {
              "type": "string"
            },
            {
              "properties": {
                "feature": {
                  "type": "string"
                },
                "line": {
                  "type": "string"
                }
              },
              "required": [
                "line"
              ],
              "type": "object"
            }
          ]
        },
        "maxItems": 1000,
        "minItems": 2,
        "type": "array"
      }
    },
    "required": [
      "members"
    ],
    "type": "object"
  },
  "maxItems": 1000,
  "type": "array"
}
```

#### Value pair 3: ` /$defs/GeoRef `

**0.45.0**

Not present.

**0.48.1**

```json
{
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
}
```

#### Value pair 4: ` /$defs/LengthExpr `

**0.45.0**

Not present.

**0.48.1**

```json
{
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
}
```

#### Value pair 5: ` /$defs/MemberGroupParams `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "description": "One group's explicit lines and independent placement, in the feature's shared section.",
  "properties": {
    "anchor": {
      "anyOf": [
        {
          "$ref": "#/$defs/AnchorParam"
        },
        {
          "type": "null"
        }
      ],
      "description": "The profile point on each line. Default: origin."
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
      "description": "The profile's rotation about each line. Default: zero."
    },
    "body_name": {
      "anyOf": [
        {
          "$ref": "#/$defs/MemberName"
        },
        {
          "type": "null"
        }
      ],
      "description": "The base name of this group's members. Default: the profile's description."
    },
    "lines": {
      "$ref": "#/$defs/LineIds",
      "description": "The frame sketch's line ids, each once; a group must list its lines."
    },
    "locate": {
      "anyOf": [
        {
          "type": "null"
        },
        {
          "items": {
            "maximum": 10000.0,
            "minimum": -10000.0,
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      ],
      "default": null,
      "description": "The profile point on each line, [x, y] in mm from the profile's own origin. Takes\nprecedence over `anchor`."
    },
    "mirror": {
      "default": null,
      "description": "Mirror the section before turning it. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "required": [
    "lines"
  ],
  "type": "object"
}
```

#### Value pair 7: ` /$defs/MemberPairParam `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "additionalProperties": false,
  "description": "One member between two points: from `a` to `b`.",
  "properties": {
    "a": {
      "$ref": "#/$defs/GeoRef",
      "description": "Where the member starts: a vertex, a sketch point (a 3D sketch node as `wire:index`), a\nconstruction point, a snap point or the origin. Not a fixed point."
    },
    "b": {
      "$ref": "#/$defs/GeoRef",
      "description": "Where it ends, somewhere else; a point as `a` is."
    },
    "id": {
      "default": null,
      "description": "The pair's id (`pair<N>`, below `next_pair`) as the feature has it, which Edit Feature\ngives back for each pair it keeps. Default: the next free one.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "a",
    "b"
  ],
  "type": "object"
}
```

#### Value pair 10: ` /$defs/Plane `

**0.45.0**

Not present.

**0.48.1**

```json
{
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
}
```

#### Value pair 11: ` /$defs/Point3 `

**0.45.0**

Not present.

**0.48.1**

```json
{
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
}
```

#### Value pair 12: ` /$defs/PointExpr3 `

**0.45.0**

Not present.

**0.48.1**

```json
{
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
```

#### Value pair 13: ` /allOf `

**0.45.0**

Not present.

**0.48.1**

```json
[
  {
    "anyOf": [
      {
        "required": [
          "sketch"
        ]
      },
      {
        "required": [
          "pairs"
        ]
      }
    ]
  },
  {
    "anyOf": [
      {
        "not": {
          "required": [
            "profile_sketch"
          ]
        },
        "required": [
          "profile"
        ]
      },
      {
        "not": {
          "required": [
            "profile"
          ]
        },
        "required": [
          "profile_sketch"
        ]
      }
    ]
  },
  {
    "anyOf": [
      {
        "properties": {
          "groups": {
            "type": "null"
          }
        }
      },
      {
        "properties": {
          "anchor": {
            "type": "null"
          },
          "angle": {
            "type": "null"
          },
          "body_name": {
            "type": "null"
          },
          "lines": {
            "type": "null"
          },
          "locate": {
            "type": "null"
          },
          "mirror": {
            "type": "null"
          }
        },
        "required": [
          "sketch"
        ]
      }
    ]
  },
  {
    "anyOf": [
      {
        "properties": {
          "groups": {
            "maxItems": 1
          }
        }
      },
      {
        "properties": {
          "coped": {
            "enum": [
              false,
              null
            ]
          },
          "corner": {
            "enum": [
              "none",
              null
            ]
          },
          "corners": {
            "maxItems": 0
          },
          "fit_ends": {
            "enum": [
              false,
              null
            ]
          },
          "flip": {
            "enum": [
              false,
              null
            ]
          },
          "gap": {
            "type": "null"
          },
          "pairs": {
            "type": "null"
          }
        }
      }
    ]
  }
]
```

#### Value pair 15: ` /description `

**0.45.0**

```json
"Lay structural members along the lines of a frame sketch: one body per line, from its start\nto its end, its cross-section square to the line. The section is a built-in `profile` or the\nprofiles of a `profile_sketch`, one of them. Each member keeps its name when other lines are\nadded or deleted. Returns the feature and the bodies it made."
```

**0.48.1**

```json
"Lay structural members along the lines of a frame sketch and between pairs of points: one\nbody per line or pair, from its start to its end, its cross-section square to it. The section\nis a built-in `profile` or the profiles of a `profile_sketch`, one of them. Each member keeps\nits name when other lines or pairs are added or deleted. Returns the feature and the bodies it\nmade."
```

#### Value pair 16: ` /properties/coped `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "default": null,
  "description": "Every butt joint cut to the other tube's real shape (its outline, radii kept, hole filled):\nbutts, ends on a tube's middle, crossings, overlaps and fitted ends. Mitres stay mitres; not\nunder `none`. Default: false.",
  "type": [
    "boolean",
    "null"
  ]
}
```

#### Value pair 17: ` /properties/corner `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/CornerParam"
    },
    {
      "type": "null"
    }
  ],
  "description": "How two members ending at one point are cut: `none` (ends square to their lines),\n`mitre`, `butt` or `auto` (each corner by its angle). Default: none. An older script's\n`coped_butt` reads as `butt` with `coped`."
}
```

#### Value pair 21: ` /properties/gap `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/LengthExpr"
    },
    {
      "type": "null"
    }
  ],
  "description": "The weld gap left at every welded end (0 to 1000 mm, a length or an expression): each mitre plane moves half\nof it back along its member, a butting end stops this far off the member it meets, and every fitted or coped\nend, a crossing's pieces' included, stands this far off; through members keep their length, and tubes notched\nwhere they overlap take none. A corner's own `gap` takes precedence. Default: 0."
}
```

#### Value pair 22: ` /properties/groups `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/MemberGroups"
    },
    {
      "type": "null"
    }
  ],
  "description": "Independently placed groups sharing the profile. Multi-group frames currently need\nsketch lines with corner none and no corner overrides, point pairs or finishing options."
}
```

#### Value pair 24: ` /properties/pairs `

**0.45.0**

Not present.

**0.48.1**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/MemberPairs"
    },
    {
      "type": "null"
    }
  ],
  "description": "Members between two points, one each, after the lines' members; each point is found\nagain whenever the design changes, so the member follows it. Give it, `sketch` or both."
}
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/FeatureNotice/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/NoticeAction/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |

Native metadata comparison only; runtime compatibility is not verified.
