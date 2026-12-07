{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "inspect.control_net_check — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/schema-inspect.control_net_check.html"
}

**Added** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.control_net_check.md)

## Native metadata

```json
{
  "input": {
    "$defs": {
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
      }
    },
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "additionalProperties": false,
    "description": "The findings on a face's control net that hints are made from: nearly coincident control\npoints, uneven creases and knots that can be removed within the tolerance. Read-only.",
    "properties": {
      "body": {
        "default": null,
        "description": "The body (needed with `{\"index\": k}`; else it narrows a point or a name to its faces).",
        "minLength": 1,
        "type": [
          "string",
          "null"
        ]
      },
      "face": {
        "description": "The face: a point [x,y,z] on it, `{\"name\": face name}` or `{\"index\": k}`.",
        "oneOf": [
          {
            "$ref": "#/$defs/Point3"
          },
          {
            "additionalProperties": false,
            "properties": {
              "name": {
                "maxLength": 512,
                "minLength": 1,
                "type": "string"
              }
            },
            "required": [
              "name"
            ],
            "type": "object"
          },
          {
            "additionalProperties": false,
            "properties": {
              "index": {
                "minimum": 0,
                "type": "integer"
              }
            },
            "required": [
              "index"
            ],
            "type": "object"
          }
        ]
      },
      "preset": {
        "default": null,
        "description": "The tolerance by name: `print` (0.2 mm, the default) or `machine` (0.05 mm).",
        "enum": [
          "print",
          "machine",
          null
        ]
      },
      "tolerance_mm": {
        "default": null,
        "description": "A typed tolerance in mm, instead of `preset`.",
        "exclusiveMinimum": 0,
        "maximum": 100.0,
        "type": [
          "number",
          "null"
        ]
      }
    },
    "required": [
      "face"
    ],
    "title": "NetCheckParams",
    "type": "object"
  },
  "output": {
    "$defs": {
      "CheckThresholds": {
        "description": "The distances the check measured the net with.",
        "properties": {
          "crease_gap_mm": {
            "description": "Two neighbouring lines whose points are this close or closer run close (a crease).",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "near_mm": {
            "description": "Two points this close or closer nearly coincide (a share of the typical spacing).",
            "format": "double",
            "type": "number"
          },
          "typical_spacing_mm": {
            "description": "The median distance between neighbouring control points.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "typical_spacing_mm",
          "near_mm",
          "crease_gap_mm"
        ],
        "type": "object"
      },
      "CheckTolerance": {
        "description": "The tolerance a check measured against.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "mm": {
            "description": "The tolerance in mm.",
            "format": "double",
            "type": "number"
          },
          "preset": {
            "anyOf": [
              {
                "$ref": "#/$defs/TolerancePreset"
              },
              {
                "type": "null"
              }
            ],
            "description": "The preset it came from; null for a typed one."
          }
        },
        "required": [
          "mm",
          "preset"
        ],
        "type": "object"
      },
      "CheckedNet": {
        "description": "The net a check read.",
        "properties": {
          "count": {
            "$ref": "#/$defs/Uv"
          },
          "degree": {
            "$ref": "#/$defs/Uv"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "surface": {
            "$ref": "#/$defs/NetSurface"
          },
          "trimmed": {
            "description": "Whether the face is less than its surface's whole natural box (the whole surface's net is\nchecked).",
            "type": "boolean"
          }
        },
        "required": [
          "surface",
          "count",
          "degree",
          "trimmed"
        ],
        "type": "object"
      },
      "CreaseFinding": {
        "description": "Two neighbouring lines of the net that nearly meet along a run, but unevenly: a gap sticks\nout of its neighbours' (a slipped point) or the gaps shrink and grow again.",
        "properties": {
          "at": {
            "description": "The midpoint of the run's middle gap, in the world frame.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "direction": {
            "$ref": "#/$defs/LineDirection"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "gaps": {
            "items": {
              "$ref": "#/$defs/CreaseGap"
            },
            "type": "array"
          },
          "id": {
            "description": "Stable while the net is unchanged: `uneven_crease:u2-3:0-7` (direction, lines, run).",
            "type": "string"
          },
          "knot": {
            "$ref": "#/$defs/CreaseKnot"
          },
          "law": {
            "$ref": "#/$defs/CreaseLaw"
          },
          "lines": {
            "description": "The two lines' indices.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "outliers": {
            "items": {
              "$ref": "#/$defs/CreaseOutlier"
            },
            "type": "array"
          },
          "run": {
            "description": "The first and last index along the run.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "turns": {
            "description": "How often the gaps (outliers left out) turn from shrinking to growing or back.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "id",
          "direction",
          "lines",
          "run",
          "gaps",
          "law",
          "outliers",
          "turns",
          "knot",
          "at"
        ],
        "type": "object"
      },
      "CreaseGap": {
        "description": "One gap of a crease run.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "gap_mm": {
            "format": "double",
            "type": "number"
          },
          "index": {
            "description": "The index along the run.",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "position_mm": {
            "description": "The distance along the run from its start.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "index",
          "position_mm",
          "gap_mm"
        ],
        "type": "object"
      },
      "CreaseKnot": {
        "description": "Where a sharp crease knot would go.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "multiplicity": {
            "description": "The multiplicity of a sharp crease (the degree that way).",
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "value": {
            "description": "The parameter in the run's `direction`.",
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "value",
          "multiplicity"
        ],
        "type": "object"
      },
      "CreaseLaw": {
        "description": "The monotonic law a run's gaps keep (outliers left out). No curve is fitted: a crease that is\nhard along part of the run and then fades smoothly is a design.",
        "properties": {
          "end_mm": {
            "description": "The last gap kept.",
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "hard": {
            "description": "The first and last index along the run of the hard stretch (gaps of at most a tenth of\n`crease_gap_mm`) at the run's start or end; null for none.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": [
              "array",
              "null"
            ]
          },
          "start_mm": {
            "description": "The first gap kept.",
            "format": "double",
            "type": "number"
          },
          "trend": {
            "$ref": "#/$defs/LawTrend"
          }
        },
        "required": [
          "trend",
          "start_mm",
          "end_mm",
          "hard"
        ],
        "type": "object"
      },
      "CreaseOutlier": {
        "description": "A gap off its run's law.",
        "properties": {
          "across_mm": {
            "description": "The part across the run.",
            "format": "double",
            "type": "number"
          },
          "along_mm": {
            "description": "The part along the run of the gap's difference from its neighbours'.",
            "format": "double",
            "type": "number"
          },
          "along_run": {
            "description": "Whether the point slipped along the run rather than across it.",
            "type": "boolean"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "gap_mm": {
            "format": "double",
            "type": "number"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "law_gap_mm": {
            "description": "The gap the law expects there: between its kept neighbours' gaps, by position.",
            "format": "double",
            "type": "number"
          },
          "off_mm": {
            "description": "How far the gap is off the law.",
            "format": "double",
            "type": "number"
          },
          "point": {
            "description": "The point of the two that is off its line's course, `[i, j]`: the one to move back.",
            "items": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            },
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          }
        },
        "required": [
          "index",
          "point",
          "gap_mm",
          "law_gap_mm",
          "off_mm",
          "along_mm",
          "across_mm",
          "along_run"
        ],
        "type": "object"
      },
      "KnotRemoved": {
        "description": "A knot value removed, and how many times.",
        "properties": {
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "times": {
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
          "value",
          "times"
        ],
        "type": "object"
      },
      "KnotsFinding": {
        "description": "Knots the kernel can remove together while the surface stays within the tolerance.",
        "properties": {
          "bound_mm": {
            "description": "The kernel's certified bound of how far the surface moves anywhere.",
            "format": "double",
            "type": "number"
          },
          "count_after": {
            "$ref": "#/$defs/Uv",
            "description": "The control points along u and v after the removal."
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "description": "Stable while the net is unchanged: `removable_knots`.",
            "type": "string"
          },
          "points_after": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "points_before": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          },
          "removed": {
            "$ref": "#/$defs/Uv2",
            "description": "The knots removed from each knot vector."
          },
          "tolerance_mm": {
            "format": "double",
            "type": "number"
          }
        },
        "required": [
          "id",
          "removed",
          "points_before",
          "points_after",
          "count_after",
          "bound_mm",
          "tolerance_mm"
        ],
        "type": "object"
      },
      "LawTrend": {
        "description": "Which way a run's gaps (outliers left out) go along it.",
        "oneOf": [
          {
            "const": "steady",
            "description": "No step that counts: an even crease.",
            "type": "string"
          },
          {
            "const": "rising",
            "description": "Never shrinking: the crease softens along the run.",
            "type": "string"
          },
          {
            "const": "falling",
            "description": "Never growing: the crease sharpens along the run.",
            "type": "string"
          },
          {
            "const": "turning",
            "description": "Shrinking and growing again: the crease comes and goes.",
            "type": "string"
          }
        ]
      },
      "LineDirection": {
        "description": "Which index two neighbouring lines of the net differ in.",
        "oneOf": [
          {
            "const": "u",
            "description": "Two u indices (rows): the run goes along v.",
            "type": "string"
          },
          {
            "const": "v",
            "description": "Two v indices (columns): the run goes along u.",
            "type": "string"
          }
        ]
      },
      "NearFinding": {
        "description": "Two control points that nearly coincide.",
        "properties": {
          "at": {
            "description": "Their midpoint, in the world frame.",
            "items": {
              "format": "double",
              "type": "number"
            },
            "maxItems": 3,
            "minItems": 3,
            "type": "array"
          },
          "distance_mm": {
            "format": "double",
            "type": "number"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "id": {
            "description": "Stable while the net is unchanged: `near_coincident:i.j-k.l`.",
            "type": "string"
          },
          "join_moves_at_most_mm": {
            "description": "How far the surface moves at most when the two are joined at their midpoint; null for a\nrational surface.",
            "format": "double",
            "type": [
              "number",
              "null"
            ]
          },
          "points": {
            "description": "The two points, `[[i, j], [k, l]]` (u index, v index).",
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
            "maxItems": 2,
            "minItems": 2,
            "type": "array"
          },
          "within_tolerance": {
            "description": "Whether that stays within the tolerance; null for a rational surface.",
            "type": [
              "boolean",
              "null"
            ]
          }
        },
        "required": [
          "id",
          "points",
          "distance_mm",
          "at",
          "join_moves_at_most_mm",
          "within_tolerance"
        ],
        "type": "object"
      },
      "NetFinding": {
        "description": "One finding on a control net, by its `kind`.",
        "oneOf": [
          {
            "$ref": "#/$defs/NearFinding",
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "kind": {
                "const": "near_coincident",
                "type": "string"
              }
            },
            "required": [
              "kind"
            ],
            "type": "object"
          },
          {
            "$ref": "#/$defs/CreaseFinding",
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "kind": {
                "const": "uneven_crease",
                "type": "string"
              }
            },
            "required": [
              "kind"
            ],
            "type": "object"
          },
          {
            "$ref": "#/$defs/KnotsFinding",
            "properties": {
              "finished_sketch": {
                "description": "Name of the sketch finished before this edit started.",
                "type": "string"
              },
              "kind": {
                "const": "removable_knots",
                "type": "string"
              }
            },
            "required": [
              "kind"
            ],
            "type": "object"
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
      "SkippedCheck": {
        "description": "A check that was not run on this net, and why.",
        "properties": {
          "check": {
            "description": "`removable_knots`.",
            "type": "string"
          },
          "finished_sketch": {
            "description": "Name of the sketch finished before this edit started.",
            "type": "string"
          },
          "reason": {
            "description": "`rational`, `unclamped`, `past_tolerance` or `failed`.",
            "type": "string"
          }
        },
        "required": [
          "check",
          "reason"
        ],
        "type": "object"
      },
      "TolerancePreset": {
        "description": "A named tolerance for the control net check.",
        "oneOf": [
          {
            "const": "print",
            "description": "0.2 mm: what a 3D printer resolves.",
            "type": "string"
          },
          {
            "const": "machine",
            "description": "0.05 mm: what a machine tool resolves.",
            "type": "string"
          }
        ]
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
              "$ref": "#/$defs/KnotRemoved"
            },
            "type": "array"
          },
          "v": {
            "items": {
              "$ref": "#/$defs/KnotRemoved"
            },
            "type": "array"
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
    "description": "What `inspect.control_net_check` returns.",
    "properties": {
      "body": {
        "description": "The body, by name.",
        "type": "string"
      },
      "face": {
        "description": "The face's index in the body.",
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "face_name": {
        "description": "The face's name, when it has one.",
        "type": [
          "string",
          "null"
        ]
      },
      "findings": {
        "description": "Every finding: nearly coincident points, then uneven creases, then removable knots.",
        "items": {
          "$ref": "#/$defs/NetFinding"
        },
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      },
      "near_truncated": {
        "description": "Whether more points nearly coincide than are listed.",
        "type": "boolean"
      },
      "net": {
        "$ref": "#/$defs/CheckedNet"
      },
      "param_warnings": {
        "description": "In the warn parameter-check mode: what the call's parameters got wrong.",
        "items": {
          "type": "string"
        },
        "type": "array"
      },
      "skipped": {
        "items": {
          "$ref": "#/$defs/SkippedCheck"
        },
        "type": "array"
      },
      "thresholds": {
        "$ref": "#/$defs/CheckThresholds"
      },
      "tolerance": {
        "$ref": "#/$defs/CheckTolerance"
      },
      "version": {
        "description": "The reply's version ([`CHECK_VERSION`]).",
        "format": "uint32",
        "minimum": 0,
        "type": "integer"
      }
    },
    "required": [
      "version",
      "body",
      "face",
      "face_name",
      "tolerance",
      "net",
      "thresholds",
      "findings",
      "near_truncated",
      "skipped"
    ],
    "title": "NetCheckReply",
    "type": "object"
  }
}
```

Native metadata comparison only; runtime compatibility is not verified.
