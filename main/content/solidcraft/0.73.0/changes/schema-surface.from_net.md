{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.from_net — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-surface.from_net.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.from_net.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
      "GivenNet": {
        "additionalProperties": false,
        "description": "A B-spline surface as data: model.control_net's reply as it prints, or its control_points and degree with any of knots, distinct_knots, weights and frame. Fields that describe the face it came from (version, body, face, face_name, clamped, periodic, domain, ties, editable, trimmed, same_sense) are read and left.",
        "properties": {
          "body": {},
          "clamped": {},
          "control_points": {
            "description": "control_points[i][j]: the point of u index i and v index j, in mm; at most 65536 in all.",
            "items": {
              "items": {
                "items": {
                  "type": "number"
                },
                "maxItems": 3,
                "minItems": 3,
                "type": "array"
              },
              "maxItems": 16384,
              "type": "array"
            },
            "maxItems": 16384,
            "type": "array"
          },
          "count": {
            "type": [
              "object",
              "null"
            ]
          },
          "degree": {
            "additionalProperties": false,
            "properties": {
              "u": {
                "maximum": 16,
                "minimum": 1,
                "type": "integer"
              },
              "v": {
                "maximum": 16,
                "minimum": 1,
                "type": "integer"
              }
            },
            "required": [
              "u",
              "v"
            ],
            "type": "object"
          },
          "distinct_knots": {
            "additionalProperties": false,
            "properties": {
              "u": {
                "items": {
                  "additionalProperties": false,
                  "properties": {
                    "multiplicity": {
                      "minimum": 1,
                      "type": "integer"
                    },
                    "value": {
                      "type": "number"
                    }
                  },
                  "required": [
                    "value",
                    "multiplicity"
                  ],
                  "type": "object"
                },
                "type": "array"
              },
              "v": {
                "items": {
                  "additionalProperties": false,
                  "properties": {
                    "multiplicity": {
                      "minimum": 1,
                      "type": "integer"
                    },
                    "value": {
                      "type": "number"
                    }
                  },
                  "required": [
                    "value",
                    "multiplicity"
                  ],
                  "type": "object"
                },
                "type": "array"
              }
            },
            "required": [
              "u",
              "v"
            ],
            "type": [
              "object",
              "null"
            ]
          },
          "domain": {},
          "editable": {},
          "face": {},
          "face_name": {},
          "frame": {
            "default": "world",
            "enum": [
              "world",
              "component",
              null
            ]
          },
          "knots": {
            "additionalProperties": false,
            "description": "Full knot vectors, count + degree + 1 each; left out: clamped uniform.",
            "properties": {
              "u": {
                "items": {
                  "type": "number"
                },
                "maxItems": 16401,
                "type": "array"
              },
              "v": {
                "items": {
                  "type": "number"
                },
                "maxItems": 16401,
                "type": "array"
              }
            },
            "required": [
              "u",
              "v"
            ],
            "type": [
              "object",
              "null"
            ]
          },
          "param_warnings": {},
          "periodic": {},
          "same_sense": {
            "type": [
              "boolean",
              "null"
            ]
          },
          "surface": {
            "enum": [
              "spline",
              "rational_spline",
              null
            ]
          },
          "ties": {},
          "trimmed": {
            "type": [
              "boolean",
              "null"
            ]
          },
          "version": {},
          "weights": {
            "description": "Each point's weight, laid out as control_points, for a rational surface.",
            "items": {
              "items": {
                "type": "number"
              },
              "type": "array"
            },
            "type": [
              "array",
              "null"
            ]
          }
        },
        "required": [
          "control_points",
          "degree"
        ],
        "type": "object"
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
    "description": "Make a sheet of one face on a B-spline surface given as data: its control points, degrees,\nknots and weights. One undo step.",
    "properties": {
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
      "name": {
        "default": null,
        "description": "The feature's name in the timeline.",
        "type": [
          "string",
          "null"
        ]
      },
      "net": {
        "$ref": "#/$defs/GivenNet"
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
      }
    },
    "required": [
      "net"
    ],
    "title": "FromNetParams",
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
      "NetCreaseReply": {
        "description": "An interior knot repeated `degree` times or more: the surface may be only\nposition-continuous across it (a crease).",
        "properties": {
          "direction": {
            "description": "`u` or `v`.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "multiplicity": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "value": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "direction",
          "value",
          "multiplicity"
        ],
        "type": "object"
      },
      "NetFrame": {
        "description": "Which frame the control points are given in.",
        "oneOf": [
          {
            "const": "world",
            "description": "Where the body is placed in the assembly.",
            "type": "string"
          },
          {
            "const": "component",
            "description": "The body's own component's frame, as it is modelled.",
            "type": "string"
          }
        ]
      },
      "NetSurface": {
        "description": "The kind of B-spline surface a net places.",
        "oneOf": [
          {
            "const": "spline",
            "description": "Every weight 1.",
            "type": "string"
          },
          {
            "const": "rational_spline",
            "description": "Weighted points (`weights`).",
            "type": "string"
          }
        ]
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
      },
      "Uv": {
        "description": "One value for u and one for v.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "u": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "v": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "u",
          "v"
        ],
        "type": "object"
      },
      "Uv2": {
        "description": "One value for u and one for v.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "u": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "type": "array"
          },
          "v": {
            "items": {
              "format": "double",
              "type": "number"
            },
            "type": "array"
          }
        },
        "required": [
          "u",
          "v"
        ],
        "type": "object"
      },
      "Uv3": {
        "description": "One value for u and one for v.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "u": {
            "type": "boolean"
          },
          "v": {
            "type": "boolean"
          }
        },
        "required": [
          "u",
          "v"
        ],
        "type": "object"
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "description": "What `surface.from_net` returns: [`FeatureResult`]'s fields, plus what the sheet is, read back\nfrom what was built.",
    "properties": {
      "area_mm2": {
        "description": "The face's exact area, in mm²; null where the kernel gives none.",
        "format": "double",
        "type": [
          "number",
          "null"
        ]
      },
      "bodies": {
        "description": "Every body after the feature.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "body": {
        "description": "The new sheet body.",
        "type": "string"
      },
      "changed_bodies": {
        "description": "Bodies that were there before and now have other geometry.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "clamped_input": {
        "$ref": "#/$defs/Uv3",
        "description": "Whether the knots given were not clamped at the domain's ends and were clamped by knot\ninsertion (no refit): the face's net is then the clamped net of the same surface, up to\nthe insertion's rounding."
      },
      "closed": {
        "$ref": "#/$defs/Uv3",
        "description": "Whether the face closes on itself along u and along v (a seam edge used twice)."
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
      "count": {
        "$ref": "#/$defs/Uv"
      },
      "creases": {
        "description": "The face's creases.",
        "items": {
          "$ref": "#/$defs/NetCreaseReply"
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
      "degree": {
        "$ref": "#/$defs/Uv",
        "description": "The face's degrees, control-point counts and knots (after clamping)."
      },
      "edges": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "error": {
        "description": "Why the feature fails to build, when it was kept in its failed state\n(`Session::set_keep_failed_features`, #34504). Left out otherwise.",
        "type": [
          "string",
          "null"
        ]
      },
      "face_name": {
        "description": "Its face's persistent name (`model.faces`), when it has one.",
        "type": [
          "string",
          "null"
        ]
      },
      "faces": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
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
      "frame": {
        "$ref": "#/$defs/NetFrame",
        "description": "The frame the net was given in."
      },
      "kink_findings": {
        "description": "How many of the body check's findings are kinks (allowed).",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "knots": {
        "$ref": "#/$defs/Uv2"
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
      "poles": {
        "description": "The sides of the face's box collapsed to a point (`u_min`, `u_max`, `v_min`, `v_max`).",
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
      "surface": {
        "$ref": "#/$defs/NetSurface"
      },
      "vertices": {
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
      "body",
      "face_name",
      "surface",
      "degree",
      "count",
      "knots",
      "clamped_input",
      "closed",
      "poles",
      "creases",
      "kink_findings",
      "faces",
      "edges",
      "vertices",
      "area_mm2",
      "frame"
    ],
    "title": "FromNetResult",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
