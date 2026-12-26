{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.prototype.tool.preview — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-form.prototype.tool.preview.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.tool.preview.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/AxisLine ` | See value pair 1 | See value pair 1 |
| ` /$defs/CircularKeep ` | See value pair 2 | See value pair 2 |
| ` /$defs/Extrude ` | See value pair 3 | See value pair 3 |
| ` /$defs/MakeCircular ` | See value pair 4 | See value pair 4 |
| ` /$defs/Pull ` | See value pair 5 | See value pair 5 |
| ` /$defs/PullAlong ` | **Not present** | ` {"enum": ["normal"], "type": "string"} ` |
| ` /$defs/PullDirection ` | See value pair 7 | See value pair 7 |
| ` /$defs/Smooth ` | See value pair 8 | See value pair 8 |
| ` /$defs/SmoothMode ` | **Not present** | ` {"oneOf": [{"const": "smooth", "description": "Toward the average of the neighbours along the cage edges.", "type": "string"}, {"const": "even_out", "description": "Only the part of that step along the cage.", "type": "string"}]} ` |
| ` /$defs/Topology/properties/blend ` | **Not present** | ` {"default": 1.0, "description": "Bridge with several segments: how far the rings follow the direction of the faces at both\nopenings, from 0 (straight lines between the openings) to 1 (the default).", "format": "double", "type": "number"} ` |
| ` /$defs/Topology/properties/offset ` | **Not present** | ` {"default": 0, "description": "Bridge: turns the pairing of the two openings' points by this many points, negative the\nother way. 0 pairs the nearest points.", "format": "int64", "type": "integer"} ` |
| ` /$defs/Topology/properties/segments ` | **Not present** | ` {"default": 1, "description": "Bridge: rows of faces across the gap, 1 to 64. Each row after the first adds a ring of\npoints between the two openings.", "format": "uint", "minimum": 0, "type": "integer"} ` |
| ` /properties/extrude ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Extrude"}, {"type": "null"}]} ` |
| ` /properties/make_circular ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/MakeCircular"}, {"type": "null"}]} ` |
| ` /properties/pull ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Pull"}, {"type": "null"}]} ` |
| ` /properties/smooth ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Smooth"}, {"type": "null"}]} ` |

#### Value pair 1: ` /$defs/AxisLine `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "type": "string"
    },
    {
      "not": {
        "anyOf": [
          {
            "required": [
              "edge"
            ]
          },
          {
            "required": [
              "face"
            ]
          },
          {
            "properties": {
              "type": {
                "enum": [
                  "edge",
                  "face"
                ]
              }
            },
            "required": [
              "type"
            ]
          }
        ]
      },
      "properties": {
        "dir": {
          "$ref": "#/$defs/Direction3"
        },
        "origin": {
          "$ref": "#/$defs/PointExpr3"
        }
      },
      "required": [
        "dir"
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
      "properties": {
        "type": {
          "enum": [
            "edge",
            "face"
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
        "type": {
          "enum": [
            "axis",
            "datum"
          ]
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    }
  ],
  "description": "An axis: X, Y or Z (any case), a construction axis's name (the plane follows it as it moves), {\"origin\"?: [x, y, z] of numbers in mm or length expressions such as \"r - 2 mm\" (default: the origin; the plane follows the expressions as the parameters change), \"dir\": [x, y, z] that isn't zero}, a construction or origin axis as saved ({\"type\": \"axis\", \"feature\"} or {\"type\": \"datum\", …}), or a straight or circular edge, or a cylinder, cone or torus face, of a body ({\"edge\": [x, y, z]} or {\"face\": [x, y, z]}, a point on it, or as saved: {\"type\": \"edge\" or \"face\", \"at\", \"name\"?}), whose axis the plane follows as the model changes."
}
```

#### Value pair 2: ` /$defs/CircularKeep `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "What Make Circular keeps.",
  "oneOf": [
    {
      "const": "average",
      "description": "Each group of turned copies meets at its mean.",
      "type": "string"
    },
    {
      "const": "sector",
      "description": "The sector centred on `sector_point` keeps its shape and is copied around.",
      "type": "string"
    }
  ]
}
```

#### Value pair 3: ` /$defs/Extrude `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "description": "One closed, flat profile of sketch curves or CAD edges, extruded along the normal of its plane.\nAt most 128 curves or edges, which do not cross or touch one another: curved parts that pass\nwithin 0.0011 mm of each other may count as touching, a thin tip such as a trailing edge does\nnot. A 3D sketch curve known only as points (as from a mesh body) is refused.",
  "properties": {
    "body": {
      "type": [
        "string",
        "null"
      ]
    },
    "caps": {
      "description": "Close both ends (true).",
      "type": [
        "boolean",
        "null"
      ]
    },
    "corner_angle": {
      "description": "The change of direction in degrees above which the profile has a sharp corner, 1..180 (30).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "curves": {
      "items": {
        "type": "string"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "distance": {
      "description": "Distance in mm along the normal of the profile's plane, 0.001..10000 either way (20).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "edges": {
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "layers": {
      "description": "Segments along the distance, 1..64 (2). The cage has at most 1875 faces, those of closed\nends included: with open ends, `segments` times `layers`.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "regenerate": {
      "default": false,
      "type": "boolean"
    },
    "segments": {
      "description": "Segments around the profile, 3..256 (16). Closed ends raise an odd number by one.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "sketch": {
      "format": "uint64",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "symmetric": {
      "description": "Half of the distance to each side of the profile (false).",
      "type": [
        "boolean",
        "null"
      ]
    }
  },
  "type": "object"
}
```

#### Value pair 4: ` /$defs/MakeCircular `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "axis": {
      "description": "One of the Form's own axes through its origin: 0 (X), 1 (Y), 2 (Z). Give this or `line`.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "keep": {
      "$ref": "#/$defs/CircularKeep"
    },
    "line": {
      "anyOf": [
        {
          "$ref": "#/$defs/AxisLine"
        },
        {
          "type": "null"
        }
      ],
      "description": "Any other axis: X, Y or Z of the active component, a construction axis by name,\n{origin?, dir} in design coordinates, or a straight or circular edge or round face picked\non a body."
    },
    "sector_point": {
      "description": "A Form point (control id) off the axis whose sector is kept; required with keep `sector`.",
      "format": "uint",
      "minimum": 0,
      "type": [
        "integer",
        "null"
      ]
    },
    "sectors": {
      "description": "Number of equal sectors around the axis, 2..64.",
      "format": "uint",
      "maximum": 64,
      "minimum": 2,
      "type": "integer"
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
  "required": [
    "sectors"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /$defs/Pull `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "body": {
      "description": "The target body, by name.",
      "type": "string"
    },
    "clearance": {
      "default": true,
      "description": "Keep the offset over the evaluated Form between the pulled points too, not only at them:\npulled points move further out where the surface between them would come nearer.",
      "type": "boolean"
    },
    "direction": {
      "anyOf": [
        {
          "$ref": "#/$defs/PullDirection"
        },
        {
          "type": "null"
        }
      ],
      "description": "Move along this line instead of to the nearest point of the target."
    },
    "faces": {
      "description": "The target's faces (record indices), at least one; all of its faces when omitted.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    },
    "max_distance": {
      "description": "Points that would land farther than this (mm) from where they are stay put. A raise for\nthe clearance comes on top of it.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "offset": {
      "default": 0.0,
      "description": "Distance in mm from the target's material; negative goes into it.",
      "format": "double",
      "type": "number"
    },
    "points": {
      "$ref": "#/$defs/ProjectionPoints",
      "description": "`surface` (the evaluated Form lands on the target) or `control` (cage points do)."
    },
    "vertices": {
      "description": "Form points to pull, at least one; every point of the Form when omitted.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "required": [
    "body"
  ],
  "type": "object"
}
```

#### Value pair 7: ` /$defs/PullDirection `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "description": "A world direction; the point moves along it either way.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "$ref": "#/$defs/PullAlong",
      "description": "The Form's normal at the point, averaged over the cage faces around it."
    }
  ],
  "description": "A line a pulled point moves along: the Form's own normal there, or a fixed world vector."
}
```

#### Value pair 8: ` /$defs/Smooth `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "additionalProperties": false,
  "properties": {
    "iterations": {
      "default": 1,
      "description": "1 to 100.",
      "format": "uint",
      "maximum": 100,
      "minimum": 1,
      "type": "integer"
    },
    "mode": {
      "$ref": "#/$defs/SmoothMode"
    },
    "points": {
      "$ref": "#/$defs/ProjectionPoints",
      "description": "Control points unless `surface` is given."
    },
    "strength": {
      "default": 0.5,
      "description": "The part of each step a point takes, above 0 and at most 1.",
      "format": "double",
      "type": "number"
    },
    "vertices": {
      "default": [],
      "description": "The points to move; every point when empty.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    },
    "weights": {
      "description": "One weight from 0 to 1 for each of `vertices`, which scales `strength` for that point.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "type": [
        "array",
        "null"
      ]
    }
  },
  "type": "object"
}
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/FinishOptions/properties/result ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/ResultKind"}, {"type": "null"}], "description": "What Finish makes. Kept on the Form itself, not among the staged options."} ` |
| ` /$defs/PullClearance ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/PullMeasured"}, {"$ref": "#/$defs/PullNotMeasured"}], "description": "How the evaluated Form stands against the target after a Pull."} ` |
| ` /$defs/PullMeasured ` | See value pair 3 | See value pair 3 |
| ` /$defs/PullNotMeasured ` | See value pair 4 | See value pair 4 |
| ` /$defs/PullReason ` | See value pair 5 | See value pair 5 |
| ` /$defs/PullReply ` | See value pair 6 | See value pair 6 |
| ` /$defs/PullSkip ` | See value pair 7 | See value pair 7 |
| ` /$defs/PullSkipped ` | See value pair 8 | See value pair 8 |
| ` /$defs/PullStanding ` | See value pair 9 | See value pair 9 |
| ` /$defs/PullTried ` | See value pair 10 | See value pair 10 |
| ` /$defs/PullVerdict ` | **Not present** | `` {"description": "`kept` is proved for the whole part, `broken` is measured at `at`; `unproven` is neither;\n`not_measured` where there is nothing to prove against.", "enum": ["kept", "broken", "unproven", "not_measured"], "type": "string"} `` |
| ` /$defs/ResultKind ` | **Not present** | ` {"description": "What a Form makes when it is finished: a solid (its cage must be closed) or a surface body.", "enum": ["solid", "surface"], "type": "string"} ` |
| ` /properties/frozen ` | **Not present** | ` {"description": "Frozen points: logical point IDs that edits leave where they are.", "items": {"format": "uint", "minimum": 0, "type": "integer"}, "type": ["array", "null"]} ` |
| ` /properties/isolated ` | **Not present** | ` {"description": "Only the active Form is shown while sculpting.", "type": ["boolean", "null"]} ` |
| ` /properties/make_circular ` | **Not present** | ` {"description": "What Make Circular did: groups (of one point per sector), fixed (points on the axis), moved,\nlargest_move, mismatched, deviation."} ` |
| ` /properties/pull ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/PullReply"}, {"type": "null"}], "description": "What Pull did, in its own reply and in its preview's: the points it moved and left, and\nwhether the evaluated Form keeps the offset."} ` |
| ` /properties/result ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/ResultKind"}, {"type": "null"}], "description": "What Finish makes, solid or surface; null for a Form saved before the choice (a closed\ncage makes a solid, an open one a surface)."} ` |
| ` /properties/symmetry/description ` | ` "The Form's own mirror plane through its origin (0 YZ, 1 XZ, 2 XY); null with symmetry off,\nbut also with a mirror about another plane, an offset one included." ` | ` "The Form's own mirror plane through its origin (0 YZ, 1 XZ, 2 XY); null with symmetry off,\nbut also with circular symmetry and a mirror about another plane, an offset one included." ` |
| ` /properties/symmetry_axis ` | **Not present** | ` {"description": "The axis of circular symmetry: {origin, dir, sectors}, origin and dir in the editor's frame\n(mm); absent with a mirror or symmetry off."} ` |
| ` /properties/symmetry_plane/description ` | ` "The mirror plane whenever the Form is mirrored: {origin, normal} in mm in the editor's\nframe." ` | ` "The mirror plane whenever the Form is mirrored (not with circular symmetry): {origin,\nnormal} in mm in the editor's frame." ` |

#### Value pair 3: ` /$defs/PullMeasured `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "The part of the Form the pull moves, judged over its whole evaluated surface.",
  "properties": {
    "at": {
      "description": "Where that was measured (mm).",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "largest_raise": {
      "description": "The largest of those raises (mm); 0 with none.",
      "format": "double",
      "type": "number"
    },
    "looks": {
      "description": "The work spent, of the kernel's limit for one pull.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "minimum": {
      "description": "The smallest signed distance from the target's material measured on the part (mm).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "offset": {
      "description": "The offset asked for (mm).",
      "format": "double",
      "type": "number"
    },
    "raised": {
      "description": "How many pulled points were raised beyond their offset.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "reached": {
      "description": "True only where the offset is proved for every point of the part (`kept`).",
      "type": "boolean"
    },
    "reason": {
      "anyOf": [
        {
          "$ref": "#/$defs/PullReason"
        },
        {
          "type": "null"
        }
      ],
      "description": "Why the verdict is `unproven` or `not_measured`."
    },
    "rest": {
      "anyOf": [
        {
          "$ref": "#/$defs/PullStanding"
        },
        {
          "type": "null"
        }
      ],
      "description": "The rest of the Form, judged the same way; null where the pull moves all of it."
    },
    "rounds": {
      "description": "How often the raise search looked at the whole part.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "tolerance": {
      "description": "How much of the offset (mm) may be missing for `kept`.",
      "format": "double",
      "type": "number"
    },
    "tried": {
      "anyOf": [
        {
          "$ref": "#/$defs/PullTried"
        },
        {
          "type": "null"
        }
      ],
      "description": "Raises that were tried and not kept: with them the offset was still measured to be\nmissed, or one of them would have passed through a surface body (then `minimum` is null)."
    },
    "verdict": {
      "$ref": "#/$defs/PullVerdict"
    }
  },
  "required": [
    "verdict",
    "reached",
    "minimum",
    "at",
    "offset",
    "tolerance",
    "rounds",
    "raised",
    "largest_raise",
    "looks",
    "rest"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/PullNotMeasured `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A Form whose surface between the points is not measured: one with refinement, Match or a\nForm Surface.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "offset": {
      "description": "The offset asked for (mm).",
      "format": "double",
      "type": "number"
    },
    "reached": {
      "type": "boolean"
    },
    "reason": {
      "$ref": "#/$defs/PullReason"
    },
    "verdict": {
      "$ref": "#/$defs/PullVerdict"
    }
  },
  "required": [
    "verdict",
    "reached",
    "reason",
    "offset"
  ],
  "type": "object"
}
```

#### Value pair 5: ` /$defs/PullReason `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Why a verdict is `unproven` or `not_measured`. `work_limit`: the kernel's work limit for one\npull was reached. `target_surface`: a face of the target has a surface the proof does not\nbound, or no boundary (a whole sphere or torus without a loop). `target_tolerance`: the target's own tolerance is too coarse for the offset's\ntolerance. `side`: the side of the target's material could not be decided at a place.\n`sheet`: a surface body without an offset, which has no side to keep to. `failed`: the kernel\nfailed on the Form or the target. `form_kind`: the Form has refinement, Match or is a Form\nSurface.",
  "enum": [
    "work_limit",
    "target_surface",
    "target_tolerance",
    "side",
    "sheet",
    "failed",
    "form_kind"
  ],
  "type": "string"
}
```

#### Value pair 6: ` /$defs/PullReply `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "What a Pull did: `pull` in the reply of `form.prototype.pull` and of its preview.",
  "properties": {
    "clearance": {
      "$ref": "#/$defs/PullClearance",
      "description": "How the evaluated Form stands against the target."
    },
    "distance": {
      "description": "The smallest and the largest signed distance of the pulled points from the target's\nmaterial now (mm); null where one of them could not be measured.",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": [
        "array",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "largest_move": {
      "description": "The farthest a pulled point went (mm).",
      "format": "double",
      "type": "number"
    },
    "offset": {
      "description": "The offset asked for (mm).",
      "format": "double",
      "type": "number"
    },
    "points": {
      "description": "Where each of them is now (mm), in the order of `vertices`.",
      "items": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "type": "array"
    },
    "pulled": {
      "description": "How many points were pulled.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "skipped": {
      "description": "How many selected points stay where they were.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "skipped_points": {
      "description": "Each point that stays, with the reason.",
      "items": {
        "$ref": "#/$defs/PullSkipped"
      },
      "type": "array"
    },
    "vertices": {
      "description": "The pulled Form points, by id.",
      "items": {
        "format": "uint",
        "minimum": 0,
        "type": "integer"
      },
      "type": "array"
    }
  },
  "required": [
    "vertices",
    "points",
    "pulled",
    "skipped",
    "skipped_points",
    "largest_move",
    "offset",
    "distance",
    "clearance"
  ],
  "type": "object"
}
```

#### Value pair 7: ` /$defs/PullSkip `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Why a selected point was not pulled. `unmeasured`: the target could not be measured there.\n`no_direction`: the Form has no normal there to pull along. `no_crossing`: the line meets no\nface of the target. `occluded`: another face of the target lies in front of the picked ones\nalong the line. `out_of_reach`: it would land farther away than `max_distance`.\n`unclassified`: the kernel could not tell the target's inside from its outside there.\n`touching`: the line only touches the target. `no_normal`: the target has no normal at the\npoint lying on it. `offset_unreachable`: no place at the offset was found (a gap too narrow,\na line along a face, or a way that passes through the target before it comes to the\noffset: the place found lies behind a thin part of it). `across_sheet`: the place at the offset lies across a surface body, so the point\nwould change sides. `mirror_plane`: the point lies on the Form's mirror plane and stays on\nit, and its place at the offset is straight off the plane, so the plane lets it go nowhere\n(a point the plane lets go part of its way is pulled that far, and `distance` tells how far\nfrom the target the pulled points are). `locked`: a point of a Form Surface's\nfixed rim. `frozen`: a frozen point, which edits leave where it is; unfreeze it to pull it.",
  "enum": [
    "unmeasured",
    "no_direction",
    "no_crossing",
    "occluded",
    "out_of_reach",
    "unclassified",
    "touching",
    "no_normal",
    "offset_unreachable",
    "across_sheet",
    "mirror_plane",
    "locked",
    "frozen"
  ],
  "type": "string"
}
```

#### Value pair 8: ` /$defs/PullSkipped `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A selected point a Pull left where it was.",
  "properties": {
    "distance": {
      "description": "With `offset_unreachable`: the signed distance from the target's material (mm) where the\npoint came nearest the offset; left out where its way passes through the target before\nit comes to the offset.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "reason": {
      "$ref": "#/$defs/PullSkip"
    },
    "vertex": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "vertex",
    "reason"
  ],
  "type": "object"
}
```

#### Value pair 9: ` /$defs/PullStanding `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "How a part of the Form stands against the target.",
  "properties": {
    "at": {
      "description": "Where that was measured (mm).",
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": [
        "array",
        "null"
      ]
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "minimum": {
      "description": "The smallest signed distance from the target's material measured on the part (mm).",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    },
    "reached": {
      "description": "True only where the offset is proved for every point of the part (`kept`).",
      "type": "boolean"
    },
    "reason": {
      "anyOf": [
        {
          "$ref": "#/$defs/PullReason"
        },
        {
          "type": "null"
        }
      ],
      "description": "Why the verdict is `unproven` or `not_measured`."
    },
    "verdict": {
      "$ref": "#/$defs/PullVerdict"
    }
  },
  "required": [
    "verdict",
    "reached",
    "minimum",
    "at"
  ],
  "type": "object"
}
```

#### Value pair 10: ` /$defs/PullTried `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Raises a Pull tried and did not keep.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "largest_raise": {
      "description": "The largest of them (mm).",
      "format": "double",
      "type": "number"
    },
    "minimum": {
      "description": "The smallest distance measured with them (mm); null where they were not made, because\none of them would have passed through a surface body.",
      "format": "double",
      "type": [
        "number",
        "null"
      ]
    }
  },
  "required": [
    "minimum",
    "largest_raise"
  ],
  "type": "object"
}
```

Native metadata comparison only; runtime compatibility is not verified.
