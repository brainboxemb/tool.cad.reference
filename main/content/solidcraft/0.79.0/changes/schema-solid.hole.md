{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "solid.hole — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-solid.hole.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.hole.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/HolePosition/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/HolePosition/description ` | See value pair 2 | See value pair 2 |
| ` /properties/references/description ` | See value pair 3 | See value pair 3 |
| ` /properties/single/description ` | See value pair 4 | See value pair 4 |
| ` /properties/thread_class/description ` | See value pair 5 | See value pair 5 |
| ` /properties/to/anyOf ` | See value pair 6 | See value pair 6 |

#### Value pair 1: ` /$defs/HolePosition/anyOf `

**0.77.0**

```json
[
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
]
```

**0.79.0**

```json
[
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
  },
  {
    "additionalProperties": false,
    "description": "A place picked before a change of the design that moved what it lies on, by that one's name (as `model.faces` lists a face) and its body's: the place goes with it.",
    "properties": {
      "body": {
        "maxLength": 512,
        "minLength": 1,
        "type": "string"
      },
      "face": {
        "maxLength": 512,
        "minLength": 1,
        "type": "string"
      },
      "point": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "point",
      "face",
      "body"
    ],
    "type": "object"
  }
]
```

#### Value pair 2: ` /$defs/HolePosition/description `

**0.77.0**

```json
"Where the hole starts, in mm: a point on a face of a body, as [x, y, z] of numbers or length expressions the hole follows (or {\"x\", \"y\", \"z\"} of numbers). The hole starts at that face and its depths are measured from it; material above it is left standing. A point off the part with a `direction` and a `depth` or `to` moves along the direction to the first face it meets (the reply's `note` says how far); a point on no face is otherwise refused. Required unless `sketch` gives the points."
```

**0.79.0**

```json
"Where the hole starts, in mm: a point on a face of a body, as [x, y, z] of numbers or length expressions the hole follows (or {\"x\", \"y\", \"z\"} of numbers). The hole starts at that face and its depths are measured from it; material above it is left standing. A point off the part with a `direction` and a `depth` or `to` moves along the direction to the first face it meets (the reply's `note` says how far); a point on no face is otherwise refused. A place picked before a change of the design that moved its face goes by the face's name, {\"point\", \"face\", \"body\"}: the hole starts straight across from it on the face as it is now. Required unless `sketch` gives the points."
```

#### Value pair 3: ` /properties/references/description `

**0.77.0**

```json
"Up to two straight edges of the hole's face, each `{edge: [x, y, z], distance}`: the centre\ngoes that far from each edge's line, in the face's plane, and follows the edges. Or one\ncircle or arc edge, `{circle: [x, y, z], offset?: [x, y]}` (lengths): the centre goes on\nthe circle's centre, put on the hole's face, moved by the offset square to the circle's\naxis (X along world X projected, else world Y), and follows the edge. With a numeric\n`position` only, not with `measure_from: \"position\"`."
```

**0.79.0**

```json
"Up to two straight edges of the hole's face, each `{edge: [x, y, z], distance}`: the centre\ngoes that far from each edge's line, in the face's plane, and follows the edges. Or one\ncircle or arc edge, `{circle: [x, y, z], offset?: [x, y]}` (lengths): the centre goes on\nthe circle's centre, put on the hole's face, moved by the offset square to the circle's\naxis (X along world X projected, else world Y), and follows the edge. With a numeric\n`position` only, not with `measure_from: \"position\"`. An edge or circle picked before a\nchange that moved it goes by its name: `{point: [x, y, z], edge: name, body: name}`."
```

#### Value pair 4: ` /properties/single/description `

**0.77.0**

```json
"With one sketch point and no `flip`: a Single hole that follows the point, drilled into the\nface there rather than square to the sketch. Default: false."
```

**0.79.0**

```json
"With one sketch point and no `flip`: a Single hole that follows the point, drilled into the\nface there rather than square to the sketch. With a `position` on a face too, the point may\nlie off that face (a sketch on another plane, a projected circle centre): the hole goes\nwhere the point, moved along the face's normal (or `direction`), meets the face, and\nfollows both the point and the face. Default: false."
```

#### Value pair 5: ` /properties/thread_class/description `

**0.77.0**

```json
"Needs `thread`: the tapped thread's tolerance class, one of the internal classes the\nthread service gives it (6H, 2B, ...); saved for drawings, it bounds a `diameter` given\nand, with `modeled`, sets the size the thread is made at. Blank text is none."
```

**0.79.0**

```json
"Needs `thread`: the tapped thread's tolerance class, one of the internal classes the\nthread service gives it (6H, 2B, ...); a G or Rp hole takes `internal`, the one tolerance\nits standard gives it, with no class letter. Saved for drawings, it bounds a `diameter`\ngiven and, with `modeled`, sets the size the thread is made at, the middle of the class.\nBlank text is none."
```

#### Value pair 6: ` /properties/to/anyOf `

**0.77.0**

```json
[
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
```

**0.79.0**

```json
[
  {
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
  {
    "additionalProperties": false,
    "description": "A place picked before a change of the design that moved what it lies on, by that one's name (as `model.faces` lists a face) and its body's: the place goes with it.",
    "properties": {
      "body": {
        "maxLength": 512,
        "minLength": 1,
        "type": "string"
      },
      "face": {
        "maxLength": 512,
        "minLength": 1,
        "type": "string"
      },
      "point": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "point",
      "face",
      "body"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A place picked before a change of the design that moved what it lies on, by that one's name (as `model.faces` lists a face) and its body's: the place goes with it.",
    "properties": {
      "body": {
        "maxLength": 512,
        "minLength": 1,
        "type": "string"
      },
      "edge": {
        "maxLength": 512,
        "minLength": 1,
        "type": "string"
      },
      "point": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "point",
      "edge",
      "body"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A place picked before a change of the design that moved what it lies on, by that one's name (as `model.faces` lists a face) and its body's: the place goes with it.",
    "properties": {
      "body": {
        "maxLength": 512,
        "minLength": 1,
        "type": "string"
      },
      "point": {
        "$ref": "#/$defs/Point3"
      },
      "vertex": {
        "maxLength": 512,
        "minLength": 1,
        "type": "string"
      }
    },
    "required": [
      "point",
      "vertex",
      "body"
    ],
    "type": "object"
  }
]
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
