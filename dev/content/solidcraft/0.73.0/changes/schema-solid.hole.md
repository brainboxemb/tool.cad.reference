{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.hole — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-solid.hole.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.hole.md)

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
    "HoleDirection": {
      "anyOf": [
        {
          "items": {
            "anyOf": [
              {
                "type": "number"
              },
              {
                "$ref": "#/$defs/NumberExpr"
              }
            ]
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        {
          "properties": {
            "x": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "$ref": "#/$defs/NumberExpr"
                }
              ]
            },
            "y": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "$ref": "#/$defs/NumberExpr"
                }
              ]
            },
            "z": {
              "anyOf": [
                {
                  "type": "number"
                },
                {
                  "$ref": "#/$defs/NumberExpr"
                }
              ]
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
      "description": "The way the hole is drilled: a non-zero [x, y, z] (or {\"x\", \"y\", \"z\"}), each a number or an expression with no unit such as \"-sin(t)\", which the hole follows as the parameters change. Default: into the face, against its outward normal (where faces of several bodies meet there, the face of a body in `targets`). One that leaves the face is kept: the hole removes nothing and says so. Ignored with sketch points unless `single`."
    },
    "HolePosition": {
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
      "description": "Where the hole starts, in mm: a point on a face of a body, as [x, y, z] of numbers or length expressions the hole follows (or {\"x\", \"y\", \"z\"} of numbers). The hole starts at that face and its depths are measured from it; material above it is left standing. A point off the part with a `direction` and a `depth` or `to` moves along the direction to the first face it meets (the reply's `note` says how far); a point on no face is otherwise refused. Required unless `sketch` gives the points."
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
    "NumberExpr": {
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
      "description": "A number with no unit, or an expression such as \"k / 2\"."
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
    "ThreadRunout": {
      "anyOf": [
        {
          "enum": [
            "standard",
            "short"
          ],
          "type": "string"
        },
        {
          "$ref": "#/$defs/LengthExpr"
        }
      ],
      "description": "Modelled threads: the inner end, away from where the thread starts, fades out over this length (it may be shorter than a turn), its section moving out of the material as it turns. standard is 2.5 pitches and short 1.25 pitches (ISO 3508). It lies past the full-form length, up to a shoulder's clearance; at a free end it lies inside the face. 0 or left out: the groove stops square, ending in its own profile. The start never fades: it runs off its free end, plain or chamfered (`tip`)."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Drill holes: one at a point on a face of a body (`position`), or one at each point of a sketch\n(`sketch`, with `points` or all of them). A hole is simple, drilled (with a drill point),\ncounterbored or countersunk, through all or to a depth or an object, sized by `diameter`, by a\ntapped `thread` (drilled with the thread service's drill) or by a bolt's `clearance` (ISO 273),\noptionally with a recess sized to a screw's `head`. One undo step.",
  "properties": {
    "body": {
      "default": null,
      "description": "The body the position was picked on: the point is read in that body's frame (a moved\ncomponent's). With no `targets` or `participants` it is the only body drilled; when either\nis given it must be among them (or `[\"*\"]`). `target_features` count like `targets`: the\nbodies they make are among those named. A name that no body has is refused.",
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
    "bridge": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Counterbore only: two 3D-printing bridge layers this thick below its floor, a slot along X\nthen a square (e.g. 0.2 mm)."
    },
    "cb_depth": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Counterbore: its depth, measured from where `depth` is. Required with `type: counterbore`\nunless `head` sizes it."
    },
    "cb_diameter": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Counterbore: its diameter. Required with `type: counterbore` unless `head` sizes it."
    },
    "clearance": {
      "default": null,
      "description": "A clearance hole for a metric bolt size, `M1.6` to `M64` (or with its pitch, `M4x0.7`), its\ndiameter from ISO 273 for `fit`. Ignored for the size when `diameter` is given.",
      "type": [
        "string",
        "null"
      ]
    },
    "cs_angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "description": "Countersink: the cone's included angle. Default: 90 deg. Blank text is the same as left\nout."
    },
    "cs_diameter": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Countersink: its diameter at the face. Required with `type: countersink` unless `head`\nsizes it."
    },
    "depth": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "description": "How deep, measured from the face the hole enters (for a sketch point inside a body, from\nthe sketch plane), or with `measure_from: \"position\"` from `position` along the axis.\nDefault: through all. Blank text is the same as left out."
    },
    "diameter": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "description": "The drill's diameter. Required unless `thread` (the thread service's drill) or `clearance`\n(ISO 273) sizes it; with either, another drill the thread or the fit takes. Blank text is\nthe same as left out."
    },
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/HoleDirection"
        },
        {
          "type": "null"
        }
      ]
    },
    "ease_out": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThreadRunout"
        },
        {
          "type": "null"
        }
      ],
      "description": "Needs `modeled`: the thread's inner end, towards the bottom, fades out over this length\n(standard 2.5 pitches, short 1.25 pitches, ISO 3508). 0 or left out: the groove stops\nsquare."
    },
    "far": {
      "anyOf": [
        {
          "enum": [
            "same"
          ],
          "type": "string"
        },
        {
          "properties": {
            "cb_depth": {
              "$ref": "#/$defs/LengthExpr"
            },
            "cb_diameter": {
              "$ref": "#/$defs/LengthExpr"
            },
            "cs_angle": {
              "$ref": "#/$defs/AngleExpr"
            },
            "cs_diameter": {
              "$ref": "#/$defs/LengthExpr"
            },
            "type": {
              "enum": [
                "counterbore",
                "countersink"
              ],
              "type": "string"
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        },
        {
          "type": "null"
        }
      ],
      "default": null,
      "description": "A seat on the far side, cut into the face where the hole comes out of the part for the last time along its axis: {type: counterbore, cb_diameter, cb_depth}, {type: countersink, cs_diameter, cs_angle? (default 90 deg)}, or \"same\" for the hole's own counterbore or countersink. Needs through all, or a `depth` or `to` that ends on that face."
    },
    "fit": {
      "default": null,
      "description": "With `clearance`: close, normal or loose (ISO 273; fine, medium and coarse are older names\nfor them), any case. Default: normal.",
      "type": [
        "string",
        "null"
      ]
    },
    "flip": {
      "default": null,
      "description": "Sketch points: drill to the other side of the sketch. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "from_position": {
      "default": null,
      "description": "True: start the hole at `position` itself, measuring its depths from there, with no run-on\nabove it. Needs `direction`, a numeric or expression `position` (no sketch points, no\n`references`) and no `to`; refused when `position` is already on a face. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "hand": {
      "default": null,
      "description": "Needs `thread`: the tapped thread's hand, right or left. Default: right.",
      "enum": [
        "right",
        "left",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "head": {
      "default": null,
      "description": "With `clearance`: the recess the screw's head sits in. `ISO 4762` (socket head) and\n`ISO 7380-1` (button head) make a counterbore (so `type` defaults to counterbore), its\ndiameter the head's dk plus `head_gap` each side, its depth the head's k plus `head_gap`.\n`ISO 10642` (countersunk head) makes a 90° countersink (unless `cs_angle` is given), its\ndiameter the head's dk plus `head_gap` each side. A `cb_diameter`, `cb_depth` or\n`cs_diameter` given keeps its value.",
      "type": [
        "string",
        "null"
      ]
    },
    "head_clearance": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Countersink only: a cylindrical access pocket above the cone, this deep from where the hole\nstarts (e.g. 1 mm), 0 or more."
    },
    "head_gap": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "With `head`: the room left each side of the head and below it, 0 up to the head's diameter.\nAn expression with parameters is kept, so the recess follows them. Default: 0.5 mm."
    },
    "measure_from": {
      "default": null,
      "description": "Where `depth` and `cb_depth` start: entry_face, the face the hole enters; or position, `position` itself along the axis, which may then lie above the face (the depths reach that much less far into the material) or inside the body (that much further), with `direction` given for a position off every face. A depth that would end at or above the entry face is refused; `thread_depth` still counts from the wall's entry. Not with `references`. Default: entry_face.",
      "enum": [
        "entry_face",
        "position",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "mirror_outward": {
      "default": null,
      "description": "A direction that leaves the face the hole starts on is mirrored into it, as designs saved\nbefore an explicit direction was kept drilled. Set on those holes, so they stay as they\nwere when edited. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "modeled": {
      "default": null,
      "description": "Needs `thread`: cut the tapped thread into the wall, as `solid.thread`'s modelled thread,\nthe hole drilled at the thread's minor diameter. False: a cosmetic thread, listed only.\nDefault: false.",
      "type": [
        "boolean",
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
    "old_surface_start": {
      "default": null,
      "description": "Sketch points: a point inside a body starts its hole at the body's surface whatever plane\nthe sketch lies on, as designs saved before #11538 drilled. Set on those holes, so they stay\nas they were when edited. Default: false.",
      "type": [
        "boolean",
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
    "points": {
      "$ref": "#/$defs/StringList",
      "description": "With `sketch`: the ids of the sketch points to drill at, 1 to 10 000 of them. Default: every\nstandalone point and circle centre of the sketch."
    },
    "position": {
      "$ref": "#/$defs/HolePosition"
    },
    "references": {
      "default": null,
      "description": "Up to two straight edges of the hole's face, each `{edge: [x, y, z], distance}`: the centre\ngoes that far from each edge's line, in the face's plane, and follows the edges. Or one\ncircle or arc edge, `{circle: [x, y, z], offset?: [x, y]}` (lengths): the centre goes on\nthe circle's centre, put on the hole's face, moved by the offset square to the circle's\naxis (X along world X projected, else world Y), and follows the edge. With a numeric\n`position` only, not with `measure_from: \"position\"`.",
      "items": true,
      "type": [
        "array",
        "null"
      ]
    },
    "series": {
      "default": null,
      "description": "Needs `thread`: the series the tapped thread is of, by its key (iso_metric_coarse, iso_metric_fine, mj, unc, unf, unef, un_constant_pitch, uns, unj, npt, nptf, npsm, npsl, npsh, bspp_g, bspt_r, pg, acme, stub_acme, trapezoidal, square, buttress_metric, buttress_inch, whitworth_bsw, whitworth_bsf, ba, knuckle, sti_inch, sti_metric, camera_filter, custom) or the catalogue's name for it (`UNC`, `Whitworth BSW`, `Custom`); matching ignores case and surrounding spaces. The designation must name a thread of it. Blank text is the same as left out.",
      "type": [
        "string",
        "null"
      ]
    },
    "single": {
      "default": null,
      "description": "With one sketch point and no `flip`: a Single hole that follows the point, drilled into the\nface there rather than square to the sketch. Default: false.",
      "type": [
        "boolean",
        "null"
      ]
    },
    "sketch": {
      "$ref": "#/$defs/IdOrName",
      "description": "The sketch whose points the holes go at, by id or name: one hole at each point, square to\nthe sketch, into the material on whichever side of its plane it is. With no `points`, every\nstandalone point and circle centre of the sketch (not line or arc ends, not the origin)."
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
      "description": "Upstream features whose live created or modified bodies are dynamically drilled alongside\n`targets`."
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
      "description": "The bodies to drill, as `participants` (which wins when both are given); `[\"*\"]` every\nbody. Default: `body` when given; else, for holes at the points of a sketch on a body's\nface, that body; else the bodies at `position` (the shown ones while some are hidden)."
    },
    "thread": {
      "default": null,
      "description": "A tapped hole: the thread's designation as the thread service reads it, of any of its\nseries (\"M6\", \"M7x0.9\", \"1/4-20 UNC\", \"G 1/4\", \"Rp 1/4\", \"1/4-18 NPT\", \"Tr20x4\", or a\ncustom \"Custom 10x1.5x60\"), or a text parameter or expression that comes to one. It has an\ninternal side. Drilled with the service's drill unless `diameter` or `clearance` is\ngiven. Cosmetic unless `modeled`. Blank text is the same as left out.",
      "type": [
        "string",
        "null"
      ]
    },
    "thread_class": {
      "default": null,
      "description": "Needs `thread`: the tapped thread's tolerance class, one of the internal classes the\nthread service gives it (6H, 2B, ...); saved for drawings, it bounds a `diameter` given\nand, with `modeled`, sets the size the thread is made at. Blank text is none.",
      "type": [
        "string",
        "null"
      ]
    },
    "thread_depth": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "Needs `thread`: how deep the thread goes, a positive length independent of the drill's\ndepth. Default: the whole useful cylindrical wall."
    },
    "tip_angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "pattern": "^[\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]*$",
          "type": "string"
        },
        {
          "type": "null"
        }
      ],
      "description": "The drill point's angle, more than 0.115° and at most 180° (180° is a flat bottom). On a\nsimple hole with a `depth` it makes a drilled one. Default for `type: drilled`: 118 deg.\nBlank text is the same as left out."
    },
    "to": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "description": "A plane the hole follows when it moves: XY, XZ, YZ or a construction plane's name. The hole is drilled to where its axis meets the plane; a plane the hole runs along is refused.",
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
          "description": "A construction point by name: the hole is drilled level with it, along its axis, and follows it when it moves.",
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
          "description": "A point of another sketch, by the sketch's id or name and the point's id: the hole is drilled level with it, along its axis, and follows it when it moves.",
          "properties": {
            "point": {
              "type": "string"
            },
            "sketch": {
              "type": [
                "integer",
                "string"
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
          "description": "A plane's name, as {plane: name}.",
          "type": "string"
        },
        {
          "description": "A target as saved ({\"type\": …}, as timeline.inspect gives it back in `to_ref`): a plane, a construction point, a sketch point or the origin.",
          "properties": {
            "type": {
              "enum": [
                "plane",
                "construct_point",
                "sketch_point",
                "origin"
              ]
            }
          },
          "required": [
            "type"
          ],
          "type": "object"
        }
      ]
    },
    "type": {
      "default": null,
      "description": "simple; drilled (with a drill point, `tip_angle`); counterbore (`cb_diameter`, `cb_depth`, `bridge`); countersink (`cs_diameter`, `cs_angle`, `head_clearance`). Default: counterbore or countersink as `head` needs, else simple.",
      "enum": [
        "simple",
        "drilled",
        "counterbore",
        "countersink",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    }
  },
  "title": "HoleParams",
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
