{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "surface.boundary — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-surface.boundary.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.boundary.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /properties/u/items/anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/v/items/anyOf ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /properties/u/items/anyOf `

**0.77.0**

```json
[
  {
    "description": "A curve of `sketch`, by id.",
    "type": "string"
  },
  {
    "description": "Sketch curves meeting end to end (planar or 3D).",
    "properties": {
      "continuity": {
        "description": "g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too).",
        "pattern": "^[gG][0-2]$",
        "type": "string"
      },
      "curves": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 1000,
            "minItems": 1,
            "type": "array"
          }
        ]
      },
      "sketch": {
        "type": [
          "number",
          "string"
        ]
      },
      "strength": {
        "description": "`strength` applies only to a body's edges with g1 or g2.",
        "type": "null"
      }
    },
    "required": [
      "curves"
    ],
    "type": "object"
  },
  {
    "anyOf": [
      {
        "properties": {
          "strength": {
            "type": "null"
          }
        }
      },
      {
        "properties": {
          "continuity": {
            "enum": [
              "g1",
              "g2",
              "G1",
              "G2"
            ]
          }
        },
        "required": [
          "continuity"
        ]
      }
    ],
    "description": "Points on a chain of a body's edges.",
    "properties": {
      "body": {
        "type": "string"
      },
      "continuity": {
        "description": "g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too).",
        "pattern": "^[gG][0-2]$",
        "type": "string"
      },
      "edges": {
        "items": {
          "$ref": "#/$defs/Point3"
        },
        "maxItems": 10000,
        "minItems": 1,
        "type": "array"
      },
      "strength": {
        "anyOf": [
          {
            "maximum": 3.0,
            "minimum": 0.1,
            "type": "number"
          },
          {
            "type": "string"
          },
          {
            "type": "null"
          }
        ],
        "description": "With g1 or g2: the tangent strength, a factor on the length of the surface's tangent across the curve (default 1, the step to the next curve; less turns sooner after the edge, more follows the face further; left at 1, it is shortened where the surface would turn back over itself beside the edge, with a warning). A number from 0.1 to 3 or an expression."
      }
    },
    "required": [
      "body",
      "edges"
    ],
    "type": "object"
  },
  {
    "description": "A side collapsed to a point: a three-sided patch.",
    "properties": {
      "point": {
        "$ref": "#/$defs/Point3"
      },
      "strength": {
        "description": "`strength` applies only to a body's edges with g1 or g2.",
        "type": "null"
      }
    },
    "required": [
      "point"
    ],
    "type": "object"
  }
]
```

**0.79.0**

```json
[
  {
    "description": "A curve of `sketch`, by id.",
    "type": "string"
  },
  {
    "description": "Sketch curves meeting end to end (planar or 3D).",
    "properties": {
      "continuity": {
        "description": "g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too), on up to all four sides.",
        "pattern": "^[gG][0-2]$",
        "type": "string"
      },
      "curves": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 1000,
            "minItems": 1,
            "type": "array"
          }
        ]
      },
      "sketch": {
        "type": [
          "number",
          "string"
        ]
      },
      "strength": {
        "description": "`strength` applies only to a body's edges with g1 or g2.",
        "type": "null"
      }
    },
    "required": [
      "curves"
    ],
    "type": "object"
  },
  {
    "anyOf": [
      {
        "properties": {
          "strength": {
            "type": "null"
          }
        }
      },
      {
        "properties": {
          "continuity": {
            "enum": [
              "g1",
              "g2",
              "G1",
              "G2"
            ]
          }
        },
        "required": [
          "continuity"
        ]
      }
    ],
    "description": "Points on a chain of a body's edges.",
    "properties": {
      "body": {
        "type": "string"
      },
      "continuity": {
        "description": "g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too), on up to all four sides.",
        "pattern": "^[gG][0-2]$",
        "type": "string"
      },
      "edges": {
        "items": {
          "$ref": "#/$defs/Point3"
        },
        "maxItems": 10000,
        "minItems": 1,
        "type": "array"
      },
      "strength": {
        "anyOf": [
          {
            "maximum": 3.0,
            "minimum": 0.1,
            "type": "number"
          },
          {
            "type": "string"
          },
          {
            "type": "null"
          }
        ],
        "description": "With g1 or g2: the tangent strength, a factor on the length of the surface's tangent across the curve (default 1, the step to the next curve; less turns sooner after the edge, more follows the face further; left at 1, it is shortened where the surface would turn back over itself beside the edge, with a warning). A number from 0.1 to 3 or an expression."
      }
    },
    "required": [
      "body",
      "edges"
    ],
    "type": "object"
  },
  {
    "description": "A side collapsed to a point: a three-sided patch.",
    "properties": {
      "point": {
        "$ref": "#/$defs/Point3"
      },
      "strength": {
        "description": "`strength` applies only to a body's edges with g1 or g2.",
        "type": "null"
      }
    },
    "required": [
      "point"
    ],
    "type": "object"
  }
]
```

#### Value pair 2: ` /properties/v/items/anyOf `

**0.77.0**

```json
[
  {
    "description": "A curve of `sketch`, by id.",
    "type": "string"
  },
  {
    "description": "Sketch curves meeting end to end (planar or 3D).",
    "properties": {
      "continuity": {
        "description": "g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too).",
        "pattern": "^[gG][0-2]$",
        "type": "string"
      },
      "curves": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 1000,
            "minItems": 1,
            "type": "array"
          }
        ]
      },
      "sketch": {
        "type": [
          "number",
          "string"
        ]
      },
      "strength": {
        "description": "`strength` applies only to a body's edges with g1 or g2.",
        "type": "null"
      }
    },
    "required": [
      "curves"
    ],
    "type": "object"
  },
  {
    "anyOf": [
      {
        "properties": {
          "strength": {
            "type": "null"
          }
        }
      },
      {
        "properties": {
          "continuity": {
            "enum": [
              "g1",
              "g2",
              "G1",
              "G2"
            ]
          }
        },
        "required": [
          "continuity"
        ]
      }
    ],
    "description": "Points on a chain of a body's edges.",
    "properties": {
      "body": {
        "type": "string"
      },
      "continuity": {
        "description": "g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too).",
        "pattern": "^[gG][0-2]$",
        "type": "string"
      },
      "edges": {
        "items": {
          "$ref": "#/$defs/Point3"
        },
        "maxItems": 10000,
        "minItems": 1,
        "type": "array"
      },
      "strength": {
        "anyOf": [
          {
            "maximum": 3.0,
            "minimum": 0.1,
            "type": "number"
          },
          {
            "type": "string"
          },
          {
            "type": "null"
          }
        ],
        "description": "With g1 or g2: the tangent strength, a factor on the length of the surface's tangent across the curve (default 1, the step to the next curve; less turns sooner after the edge, more follows the face further; left at 1, it is shortened where the surface would turn back over itself beside the edge, with a warning). A number from 0.1 to 3 or an expression."
      }
    },
    "required": [
      "body",
      "edges"
    ],
    "type": "object"
  },
  {
    "description": "A side collapsed to a point: a three-sided patch.",
    "properties": {
      "point": {
        "$ref": "#/$defs/Point3"
      },
      "strength": {
        "description": "`strength` applies only to a body's edges with g1 or g2.",
        "type": "null"
      }
    },
    "required": [
      "point"
    ],
    "type": "object"
  }
]
```

**0.79.0**

```json
[
  {
    "description": "A curve of `sketch`, by id.",
    "type": "string"
  },
  {
    "description": "Sketch curves meeting end to end (planar or 3D).",
    "properties": {
      "continuity": {
        "description": "g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too), on up to all four sides.",
        "pattern": "^[gG][0-2]$",
        "type": "string"
      },
      "curves": {
        "anyOf": [
          {
            "type": "string"
          },
          {
            "items": {
              "type": "string"
            },
            "maxItems": 1000,
            "minItems": 1,
            "type": "array"
          }
        ]
      },
      "sketch": {
        "type": [
          "number",
          "string"
        ]
      },
      "strength": {
        "description": "`strength` applies only to a body's edges with g1 or g2.",
        "type": "null"
      }
    },
    "required": [
      "curves"
    ],
    "type": "object"
  },
  {
    "anyOf": [
      {
        "properties": {
          "strength": {
            "type": "null"
          }
        }
      },
      {
        "properties": {
          "continuity": {
            "enum": [
              "g1",
              "g2",
              "G1",
              "G2"
            ]
          }
        },
        "required": [
          "continuity"
        ]
      }
    ],
    "description": "Points on a chain of a body's edges.",
    "properties": {
      "body": {
        "type": "string"
      },
      "continuity": {
        "description": "g0 (the default), or on a body's edges g1 (tangent to the face beside a surface's open edge) or g2 (its curvature too), on up to all four sides.",
        "pattern": "^[gG][0-2]$",
        "type": "string"
      },
      "edges": {
        "items": {
          "$ref": "#/$defs/Point3"
        },
        "maxItems": 10000,
        "minItems": 1,
        "type": "array"
      },
      "strength": {
        "anyOf": [
          {
            "maximum": 3.0,
            "minimum": 0.1,
            "type": "number"
          },
          {
            "type": "string"
          },
          {
            "type": "null"
          }
        ],
        "description": "With g1 or g2: the tangent strength, a factor on the length of the surface's tangent across the curve (default 1, the step to the next curve; less turns sooner after the edge, more follows the face further; left at 1, it is shortened where the surface would turn back over itself beside the edge, with a warning). A number from 0.1 to 3 or an expression."
      }
    },
    "required": [
      "body",
      "edges"
    ],
    "type": "object"
  },
  {
    "description": "A side collapsed to a point: a three-sided patch.",
    "properties": {
      "point": {
        "$ref": "#/$defs/Point3"
      },
      "strength": {
        "description": "`strength` applies only to a body's edges with g1 or g2.",
        "type": "null"
      }
    },
    "required": [
      "point"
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
