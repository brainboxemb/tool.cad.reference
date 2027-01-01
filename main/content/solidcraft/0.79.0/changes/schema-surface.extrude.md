{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "surface.extrude — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-surface.extrude.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.extrude.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/Direction3 ` | See value pair 1 | See value pair 1 |
| ` /$defs/Plane ` | See value pair 2 | See value pair 2 |
| ` /$defs/PointExpr3 ` | See value pair 3 | See value pair 3 |
| ` /description ` | See value pair 4 | See value pair 4 |
| ` /properties/from ` | See value pair 5 | See value pair 5 |

#### Value pair 1: ` /$defs/Direction3 `

**0.77.0**

Not present.

**0.79.0**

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
  "description": "A direction: [x, y, z] or {\"x\", \"y\", \"z\"}. Only which way it points counts, so it has no unit."
}
```

#### Value pair 2: ` /$defs/Plane `

**0.77.0**

Not present.

**0.79.0**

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
}
```

#### Value pair 3: ` /$defs/PointExpr3 `

**0.77.0**

Not present.

**0.79.0**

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

#### Value pair 4: ` /description `

**0.77.0**

```json
"Extrude a sketch's curves or profiles into a surface body: walls only, no caps.\n\nThe extent keys `solid.extrude` has beyond these (`through_all`, `extent`, `taper2` and\n`from`) are left out: a surface extrude refuses them as \"not supported yet\"."
```

**0.79.0**

```json
"Extrude a sketch's curves or profiles into a surface body: walls only, no caps.\n\nThe extent keys `solid.extrude` has beyond these (`through_all`, `extent`, `taper2` and\n`profile_offset`) are left out: a surface extrude refuses them as \"not supported yet\"."
```

#### Value pair 5: ` /properties/from `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/Point3"
    },
    {
      "description": "A plane the extent follows when it moves: XY, XZ, YZ or a construction plane's name. A plane parallel to the sketch ends the extrude on it; a plane at a slant cuts the end along it; a plane the extrusion runs along is refused.",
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
      "description": "A construction point by name: the extrude ends on the plane through it, parallel to the sketch, and follows it when it moves.",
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
      "description": "A point of another sketch, by the sketch's id or name and the point's id: the extrude ends on the plane through it, parallel to the sketch, and follows it (and its part) when it moves.",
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
  ],
  "description": "From Object: start at this face or point instead of the sketch plane (plus\n`start_offset`), or at a plane or point the extrude follows when it moves. A face or plane\nat a slant to the sketch, and a curved face, are refused."
}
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
