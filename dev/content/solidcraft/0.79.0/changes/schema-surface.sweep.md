{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "surface.sweep — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-surface.sweep.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.sweep.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/SweepOrientation/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/SweepOrientation/description ` | See value pair 2 | See value pair 2 |
| ` /properties/profile_body ` | **Not present** | `` {"description": "The name of the body `profile_edges` are on. Needed only where edges of several bodies meet\nat the first point.", "type": ["string", "null"]} `` |
| ` /properties/profile_edges ` | See value pair 4 | See value pair 4 |
| ` /properties/whole_curves/description ` | See value pair 5 | See value pair 5 |

#### Value pair 1: ` /$defs/SweepOrientation/anyOf `

**0.77.0**

```json
[
  {
    "enum": [
      "perpendicular",
      "parallel"
    ],
    "type": "string"
  },
  {
    "$ref": "#/$defs/Direction3"
  },
  {
    "properties": {
      "direction": {
        "$ref": "#/$defs/Direction3"
      }
    },
    "required": [
      "direction"
    ],
    "type": "object"
  }
]
```

**0.79.0**

```json
[
  {
    "enum": [
      "perpendicular",
      "parallel"
    ],
    "type": "string"
  },
  {
    "$ref": "#/$defs/Direction3"
  },
  {
    "properties": {
      "direction": {
        "$ref": "#/$defs/Direction3"
      }
    },
    "required": [
      "direction"
    ],
    "type": "object"
  },
  {
    "properties": {
      "angle": {
        "anyOf": [
          {
            "$ref": "#/$defs/AngleExpr"
          },
          {
            "type": "null"
          }
        ]
      },
      "body": {
        "minLength": 1,
        "type": "string"
      },
      "faces": {
        "items": {
          "$ref": "#/$defs/Point3"
        },
        "maxItems": 1000,
        "minItems": 1,
        "type": "array"
      }
    },
    "required": [
      "faces",
      "body"
    ],
    "type": "object"
  },
  {
    "properties": {
      "faces": {
        "properties": {
          "angle": {
            "anyOf": [
              {
                "$ref": "#/$defs/AngleExpr"
              },
              {
                "type": "null"
              }
            ]
          },
          "body": {
            "minLength": 1,
            "type": "string"
          },
          "faces": {
            "items": {
              "$ref": "#/$defs/Point3"
            },
            "maxItems": 1000,
            "minItems": 1,
            "type": "array"
          }
        },
        "required": [
          "faces",
          "body"
        ],
        "type": "object"
      }
    },
    "required": [
      "faces"
    ],
    "type": "object"
  }
]
```

#### Value pair 2: ` /$defs/SweepOrientation/description `

**0.77.0**

```json
"How the profile turns as it follows the path: perpendicular (the default), square to the path and turning with it; parallel, as drawn, moving without turning (the path must keep crossing the profile's plane); or a direction, [x, y, z], {\"x\", \"y\", \"z\"} or {\"direction\": [x, y, z]}, not zero: square to the path, its turn about the path fixed so that the direction's projection onto the profile stays where it was at the start. Matching ignores case."
```

**0.79.0**

```json
"How the profile turns as it follows the path: perpendicular (the default), square to the path and turning with it; parallel, as drawn, moving without turning (the path must keep crossing the profile's plane); a direction, [x, y, z], {\"x\", \"y\", \"z\"} or {\"direction\": [x, y, z]}, not zero: square to the path, its turn about the path fixed so that the direction's projection onto the profile stays where it was at the start; or the faces the path lies on, {\"faces\": [points on them], \"body\": name, \"angle\"}: square to the path, the profile keeping the angle to the faces' normal it has at the start, turned by `angle` there (default 0, right hand about the path). The path must lie on the faces within 0.01 mm. Matching ignores case."
```

#### Value pair 4: ` /properties/profile_edges `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "$ref": "#/$defs/PathEdgePoints",
  "description": "Points on a body's edges to sweep instead of a sketch's curves, 1 to 1000: edges that all lie\nround one flat face. They come into a sketch on that face as linked curves, so the sweep\nfollows them when the body changes."
}
```

#### Value pair 5: ` /properties/whole_curves/description `

**0.77.0**

```json
"Default true: each run of spans of one spline or ellipse is one wall, as surface.extrude's\nare (not with a twist, an end scale, rails or an orientation direction). False: a wall per\nspan, as surface sweeps saved before it keep."
```

**0.79.0**

```json
"Default true: each run of spans of one spline or ellipse is one wall, as surface.extrude's\nare (not with a twist, an end scale, rails or an orientation by a direction or faces). False: a wall per\nspan, as surface sweeps saved before it keep."
```

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/BoundarySide ` | See value pair 1 | See value pair 1 |
| ` /$defs/BrokenFeature ` | See value pair 2 | See value pair 2 |
| ` /$defs/EdgeReport ` | See value pair 3 | See value pair 3 |
| ` /$defs/Metric ` | See value pair 4 | See value pair 4 |
| ` /$defs/Verdict ` | **Not present** | ` {"enum": ["smooth", "curvature_jump", "sharp", "gap"], "type": "string"} ` |
| ` /properties/broken ` | **Not present** | `` {"description": "A fillet or chamfer made with `after` and `allow_errors: true`: the later features it\nbroke; empty when it broke none. Left out otherwise.", "items": {"$ref": "#/$defs/BrokenFeature"}, "type": ["array", "null"]} `` |
| ` /properties/sides ` | See value pair 7 | See value pair 7 |

#### Value pair 1: ` /$defs/BoundarySide `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "How one side of a boundary surface meets the faces beside it, measured on the surface as built.",
  "properties": {
    "body": {
      "description": "The body its edges are on.",
      "type": "string"
    },
    "continuity": {
      "description": "The continuity asked for: g1 or g2.",
      "type": "string"
    },
    "curve": {
      "description": "The curve: `U1` is the first of `u`, `V2` the second of `v`.",
      "type": "string"
    },
    "edges": {
      "description": "Each of the curve's edges, as `inspect.continuity` reports a seam at its default stations\nand tolerances: the largest gap, angle and curvature difference, each with its place in the\nworld. Of an edge that runs on past the surface's corners, the part between them. `edge` is\nthe edge's index in `body`, or with `operation: join` in the joined body, where one edge can\nbe several seams.",
      "items": {
        "$ref": "#/$defs/EdgeReport"
      },
      "type": "array"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "skipped": {
      "description": "Edges left out of the measurement.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "unmeasured": {
      "description": "Edges that could not be measured.",
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "curve",
    "body",
    "continuity",
    "edges",
    "skipped",
    "unmeasured"
  ],
  "type": "object"
}
```

#### Value pair 2: ` /$defs/BrokenFeature `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A feature a move broke, which worked before.",
  "properties": {
    "error": {
      "description": "Why it fails now.",
      "type": "string"
    },
    "feature": {
      "description": "The feature's name.",
      "type": "string"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    }
  },
  "required": [
    "feature",
    "error"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /$defs/EdgeReport `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "properties": {
    "curvature_change_jump_per_mm2": {
      "$ref": "#/$defs/Metric"
    },
    "curvature_change_rate_jump_per_mm3": {
      "$ref": "#/$defs/Metric"
    },
    "curvature_jump_per_mm": {
      "$ref": "#/$defs/Metric"
    },
    "edge": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "gap_mm": {
      "$ref": "#/$defs/Metric"
    },
    "length_mm": {
      "format": "double",
      "type": "number"
    },
    "normal_angle_deg": {
      "$ref": "#/$defs/Metric"
    },
    "order": {
      "description": "The highest continuity order met along the whole edge (`g0`…`g4`), null where the faces do\nnot meet.",
      "type": [
        "string",
        "null"
      ]
    },
    "samples": {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    "verdict": {
      "$ref": "#/$defs/Verdict"
    }
  },
  "required": [
    "edge",
    "length_mm",
    "samples",
    "gap_mm",
    "normal_angle_deg",
    "curvature_jump_per_mm",
    "curvature_change_jump_per_mm2",
    "curvature_change_rate_jump_per_mm3",
    "order",
    "verdict"
  ],
  "type": "object"
}
```

#### Value pair 4: ` /$defs/Metric `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "properties": {
    "at": {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "edge_fraction": {
      "format": "double",
      "type": "number"
    },
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "value": {
      "format": "double",
      "type": "number"
    }
  },
  "required": [
    "value",
    "at",
    "edge_fraction"
  ],
  "type": "object"
}
```

#### Value pair 7: ` /properties/sides `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "A boundary surface's sides with g1 or g2, `u` before `v`: how the surface meets the faces\nbeside each. Left out by every other feature, and where no side has either.",
  "items": {
    "$ref": "#/$defs/BoundarySide"
  },
  "type": "array"
}
```

Native metadata comparison only; runtime compatibility is not verified.
