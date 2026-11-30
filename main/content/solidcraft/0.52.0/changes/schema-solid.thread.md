{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.thread — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-solid.thread.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/solid.thread.md)

[Current command](../commands/solid.thread.md)

## Input: introduced

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.50.0**

```json
null
```

**0.52.0**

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
    "ThreadFacePoint": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "properties": {
            "point": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "point"
          ],
          "type": "object"
        }
      ],
      "description": "A point on the cylindrical face to thread, in mm: [x, y, z], {\"x\", \"y\", \"z\"} or {\"point\": [x, y, z]}. Give it or `faces`."
    },
    "ThreadFaces": {
      "description": "The cylindrical faces to thread with the same options, 1 to 1024, each {\"body\", \"point\"}: the body's exact world name or an unambiguous definition name, and a point on the face in mm. Every body must belong to the same component. An automatic size fits each face on its own. Not with `face`.",
      "items": {
        "properties": {
          "body": {
            "type": "string"
          },
          "point": {
            "$ref": "#/$defs/Point3"
          }
        },
        "required": [
          "body",
          "point"
        ],
        "type": "object"
      },
      "maxItems": 1024,
      "minItems": 1,
      "type": "array"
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
    },
    "ThreadUpTo": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "$ref": "#/$defs/Plane"
        }
      ],
      "description": "Where the thread ends: a point in mm, such as on a shoulder face (the thread runs to its place along the axis), or a plane (the thread runs to where the plane crosses the axis). Not with `length`."
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Put a cosmetic or modelled thread on cylindrical faces: a shaft's (external) or a hole's\n(internal). Cosmetic: the model is unchanged and `model.threads` lists the thread. Modelled\n(`modeled: true`): the thread's profile is cut into the body. Past a free end the groove runs\nout a pitch into the air (or through a chamfer). At a shoulder, a head or a blind hole's bottom\nit stops with its section clear of it. A hole as wide as the thread or wider is narrowed to the\nthread's minor diameter first, and the reply's `warning` says so, unless its wall is open along\nthe thread (a cross hole, a cut through the side, a slanted end), which is refused with the\ndrill to use. A shaft thicker than the thread is refused with the size to make it. One undo\nstep.",
  "properties": {
    "chamfer_angle": {
      "anyOf": [
        {
          "$ref": "#/$defs/AngleExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "A chamfered tip's angle to the axis. Default: 45 deg. Only with `tip: start` or `both`."
    },
    "chamfer_depth": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "A chamfered tip's depth, radial from the major diameter. Default for a metric thread: down to\nthe external minor diameter d3 = d - 1.226869 P (ISO 724), the largest ISO 4753 allows; other\nforms give their own. Only with `tip: start` or `both`."
    },
    "continuous_flanks": {
      "description": "False keeps the older construction: half-turn faces, and the groove cut before the chamfer.\nDefault: true.",
      "type": "boolean"
    },
    "designation": {
      "default": null,
      "description": "The size, as its standard writes it: metric \"M8\", \"M8x1\", \"M16xPh3P1.5\", with an optional\nISO 965-1 tolerance class kept in the callout (\"M8-6g\" on a shaft, \"M8-6H\" in a hole); unified\n\"1/4-20 UNC-2A\", \"#10-32 UNF\"; trapezoidal \"Tr20x4\", \"Tr40x14(P7)\"; buttress \"S20x4\"; acme\n\"1/2-10 ACME\"; buttress_asme \"2.5-8 BUTT\"; bspp \"G 1/2\"; rp \"Rp 1/2\"; bspt \"R 1/2\"\n(external) or \"Rc 1/2\" (internal); npt \"1/2-14 NPT\". Blank text is the same as left out.\nAlso accepts a text parameter name or a text expression, as in sketch.text\n(`size_name` or `'M' + number(size, 0)`). Literal designations take precedence.\nThe expression is saved and evaluated on every rebuild, including configuration changes.\nAn unknown evaluated designation is refused with its evaluated text.\npitch x included angle, mm and degrees, 20° to 90°). Blank text is the same as left out.\nDefault: the standard size that fits the face: a shaft by its major diameter, a hole by its\nnominal diameter (a 12 mm hole is M12), else the size whose tap drill it is.",
      "type": [
        "string",
        "null"
      ]
    },
    "ease_in": {
      "default": null,
      "description": "Gone: always refused, with a note. A thread's start runs off its free end, plain or\nchamfered (`tip: start`); fade the inner end with `ease_out`."
    },
    "ease_out": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThreadRunout"
        },
        {
          "type": "null"
        }
      ]
    },
    "extent": {
      "default": null,
      "description": "How far the thread runs: full (the whole face, with no `length` or `up_to`), length (needs `length`) or up_to (needs `up_to`). Default: length when `length` is given, up_to when `up_to` is, else full.",
      "enum": [
        "full",
        "length",
        "up_to",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "face": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThreadFacePoint"
        },
        {
          "type": "null"
        }
      ]
    },
    "faces": {
      "$ref": "#/$defs/ThreadFaces"
    },
    "form": {
      "default": null,
      "description": "The thread's form: metric (ISO 68-1), unified (ASME B1.1), trapezoidal (ISO 2904), acme (ASME B1.5), buttress (DIN 513, 3°/30°), buttress_asme (ASME B1.9, 7°/45°), bspp (ISO 228-1, 55° parallel), rp (ISO 7-1's parallel internal thread), bspt (ISO 7-1, 55° taper), npt (ASME B1.20.1, 60° taper) or custom (not a standard: the ISO 68-1 basic profile at the included angle its designation gives, 20° to 90°). Matching ignores case and surrounding spaces. square is refused: no current standard defines it. Default: the form `designation` names, else metric.",
      "type": [
        "string",
        "null"
      ]
    },
    "from": {
      "anyOf": [
        {
          "$ref": "#/$defs/Point3"
        },
        {
          "type": "null"
        }
      ],
      "description": "A point near the end of the face the thread starts at, in mm. Default: the face's only free\nend (the one with no material past it); else the end the `face` point lies within a third of\nthe face of. A pick in the middle of a face whose ends are alike is refused."
    },
    "hand": {
      "default": null,
      "description": "Which way the thread turns: right, left, or both (a right- and a left-handed groove crossing, as on a reversing screw). Default: right.",
      "enum": [
        "right",
        "left",
        "both",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "length": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far the thread runs, from where it starts (the end it starts at, or `offset` in from it).\nNot with `up_to`."
    },
    "modeled": {
      "default": null,
      "description": "True: cut the thread into the body. False: a cosmetic thread, which leaves the model as it\nis. Default: false.",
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
    "offset": {
      "anyOf": [
        {
          "$ref": "#/$defs/LengthExpr"
        },
        {
          "type": "null"
        }
      ],
      "description": "How far in from the end it starts at (`from`) the thread starts, leaving that much of the face\nplain; `length` and `up_to` are measured from there. 0 or more, shorter than the face; not\nwith `tip: start` or a taper pipe thread. Default: 0, the thread starts at that end."
    },
    "old_auto_size": {
      "default": null,
      "description": "True: an automatic size keeps the rule of designs saved before a hole was sized by its\nnominal diameter (a 12 mm hole is M14). Set on those threads, so they stay as they were when\nedited. Ignored with a `designation`. Default: false.",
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
      "description": "The bodies taking part, which every feature records; each an existing body or `*`. A\nthread finds its faces by their points (and the bodies `faces` names), whatever this lists."
    },
    "single_face_selection": {
      "description": "True: the Thread came from a single face picked on its own, and keeps replacing that one\nface when it is edited. Needs exactly one entry in `faces`. Default: false.",
      "type": "boolean"
    },
    "starts": {
      "default": null,
      "description": "How many grooves, each a turn's starts-th further round: the lead is starts times the\npitch. A whole number from 1 to 8. A designation that gives the lead gives the starts.\nDefault: 1.",
      "format": "uint32",
      "maximum": 8,
      "minimum": 1,
      "type": [
        "integer",
        "null"
      ]
    },
    "steep_flank": {
      "default": null,
      "description": "For the buttress forms only (refused with any other form): which end of the thread the steep flank of the screw's teeth faces, start or end. Default: end, the way the thread's axis points.",
      "enum": [
        "start",
        "end",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "tip": {
      "default": null,
      "description": "Modelled external threads: a chamfered end as in ISO 4753, the last teeth tapering into the cone. none; start (the end the thread starts from, which must be free); or both (each free end the thread reaches). Default: none. A cosmetic thread refuses start and both.",
      "enum": [
        "none",
        "start",
        "both",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "up_to": {
      "anyOf": [
        {
          "$ref": "#/$defs/ThreadUpTo"
        },
        {
          "type": "null"
        }
      ]
    }
  },
  "title": "ThreadParams",
  "type": "object"
}
```

## Output: introduced

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` (root) ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` (root) `

**0.50.0**

```json
null
```

**0.52.0**

```json
{
  "$defs": {
    "ModelThread": {
      "description": "A cosmetic thread: on which cylinder, its size, and the threaded part of the axis.",
      "properties": {
        "axis": {
          "description": "The axis direction, a unit vector.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "axis_point": {
          "description": "A point on the axis, which `start` and `end` are measured from.",
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "body": {
          "description": "The body it is on.",
          "type": "string"
        },
        "designation": {
          "description": "Its size and any tolerance class, such as `M6x1`, `M8-6g` or `1/4-20 UNC-2A`.",
          "type": "string"
        },
        "end": {
          "description": "Where it ends (mm).",
          "format": "double",
          "type": "number"
        },
        "feature": {
          "description": "The id of the thread feature.",
          "format": "uint64",
          "minimum": 0,
          "type": "integer"
        },
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
        "form": {
          "$ref": "#/$defs/ThreadForm",
          "description": "Its form."
        },
        "hand": {
          "$ref": "#/$defs/ThreadHand",
          "description": "Which way it turns."
        },
        "internal": {
          "description": "Whether it is cut into a hole rather than on a shaft.",
          "type": "boolean"
        },
        "major_diameter": {
          "description": "Its major diameter (mm).",
          "format": "double",
          "type": "number"
        },
        "pitch": {
          "description": "Its pitch (mm).",
          "format": "double",
          "type": "number"
        },
        "radius": {
          "description": "The radius of the cylindrical face it is on (mm).",
          "format": "double",
          "type": "number"
        },
        "start": {
          "description": "Where the threaded part starts along the axis from `axis_point` (mm).",
          "format": "double",
          "type": "number"
        },
        "starts": {
          "description": "How many starts it has.",
          "format": "uint32",
          "minimum": 0,
          "type": "integer"
        }
      },
      "required": [
        "feature",
        "body",
        "designation",
        "major_diameter",
        "radius",
        "pitch",
        "internal",
        "form",
        "hand",
        "starts",
        "axis_point",
        "axis",
        "start",
        "end"
      ],
      "type": "object"
    },
    "ThreadForm": {
      "description": "A thread form: ISO metric and Unified inch 60°, metric trapezoidal 30°, Acme 29°, metric buttress 3°/30°,\nbuttress inch 7°/45°, square, the 55° and 60° pipe threads, and a custom profile (the ISO 68-1\nbasic profile at the included angle its designation gives).",
      "enum": [
        "metric",
        "unified",
        "trapezoidal",
        "acme",
        "buttress",
        "buttress_asme",
        "square",
        "bspp",
        "rp",
        "bspt",
        "npt",
        "custom"
      ],
      "type": "string"
    },
    "ThreadHand": {
      "description": "Which way a thread turns.",
      "oneOf": [
        {
          "enum": [
            "right",
            "left"
          ],
          "type": "string"
        },
        {
          "const": "both",
          "description": "A right- and a left-handed groove crossing on one face (a reversing screw).",
          "type": "string"
        }
      ]
    }
  },
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "What `solid.thread` returns.",
  "properties": {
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
    "name": {
      "description": "The new feature's name.",
      "type": "string"
    },
    "param_warnings": {
      "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "thread": {
      "anyOf": [
        {
          "$ref": "#/$defs/ModelThread"
        },
        {
          "type": "null"
        }
      ],
      "description": "The cosmetic thread as `model.threads` lists it (the first face's, with `faces`), or `null`\nfor a modelled thread."
    },
    "threads": {
      "description": "With `faces`: each face's cosmetic thread, in the order given (empty for a modelled thread).\nLeft out with `face`.",
      "items": {
        "$ref": "#/$defs/ModelThread"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "warning": {
      "description": "A warning from the evaluation, such as a hole narrowed to the thread's minor diameter.\nLeft out when there is none.",
      "type": [
        "string",
        "null"
      ]
    }
  },
  "required": [
    "feature",
    "name",
    "thread"
  ],
  "title": "ThreadFeatureResult",
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
