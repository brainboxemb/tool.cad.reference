{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.dimension.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-drawing.dimension.add.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.add.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/BendParam ` | See value pair 1 | See value pair 1 |
| ` /$defs/DrawingDimensionAngleLine ` | See value pair 2 | See value pair 2 |
| ` /$defs/DrawingDimensionCorner/description ` | See value pair 3 | See value pair 3 |
| ` /$defs/DrawingViewId/description ` | ` "A view's id: 13 characters of lowercase Crockford base32." ` | ` "An existing view id (priority), saved Browser name, printed label text (e.g. B-B), or structural label (e.g. Section of Front) in the open drawing. Text is trimmed, case-sensitive, and must identify exactly one view across all forms." ` |
| ` /$defs/DrawingViewId/pattern ` | ` "^[0-9a-hjkmnp-tv-z]{13}$" ` | **Not present** |
| ` /$defs/EndStyle ` | See value pair 6 | See value pair 6 |
| ` /$defs/FlatPlaceParam ` | See value pair 7 | See value pair 7 |
| ` /$defs/KindParam/oneOf ` | See value pair 8 | See value pair 8 |
| ` /$defs/RoleParam ` | **Not present** | ` {"description": "A dimension's role.", "enum": ["normal", "auxiliary", "exact"], "type": "string"} ` |
| ` /properties/first_end ` | **Not present** | ` {"$ref": "#/$defs/EndStyle", "description": "How its dimension lines end at the first thing it measures from, over its sheet's: by default\nas its sheet's do. A diameter's first end is the rim nearest its text."} ` |
| ` /properties/fraction_denominator ` | See value pair 11 | See value pair 11 |
| ` /properties/length_format ` | **Not present** | `` {"description": "How it writes its length, `decimal` (with its own `decimals`) or `fractional_inch` (where the\ndrawing's unit is the inch); the drawing's when not given.", "type": "string"} `` |
| ` /properties/line_through_mm/description ` | `` "A point its dimension line, arc or leader passes through, as `text_to_mm` and as edit's drag\ntakes it: it sets `offset_mm`, or a radial one's `text`." `` | `` "A point its dimension line, arc or leader passes through, as `text_to_mm` and as edit's drag\ntakes it: it sets `offset_mm`, or a radial one's `text`. The same placement limits apply." `` |
| ` /properties/offset_mm/description ` | See value pair 14 | See value pair 14 |
| ` /properties/role ` | **Not present** | `` {"$ref": "#/$defs/RoleParam", "description": "`normal` (the default), `auxiliary`, a reference dimension shown in parentheses, or `exact`, a\nbasic dimension shown in a box; not a chain's or a set's, and never with a tolerance."} `` |
| ` /properties/second_end ` | **Not present** | ` {"$ref": "#/$defs/EndStyle", "description": "How its dimension lines end at the other end, over its sheet's. A radius has none."} ` |
| ` /properties/text_height ` | **Not present** | ` {"description": "The height its text is set at, in millimetres, 1 to 50; the drawing's when not given.", "format": "double", "type": "number"} ` |
| ` /properties/text_to_mm/description ` | See value pair 18 | See value pair 18 |
| ` /properties/view/description ` | **Not present** | ` "An existing view id (priority), saved Browser name, printed label text, or structural label in the open drawing; text is trimmed, case-sensitive, and must identify exactly one view across all forms." ` |

#### Value pair 1: ` /$defs/BendParam `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "format": "uint",
      "minimum": 0,
      "type": "integer"
    },
    {
      "items": {
        "format": "double",
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  ],
  "description": "A bend line by its number in the bend table, or by a point on it."
}
```

#### Value pair 2: ` /$defs/DrawingDimensionAngleLine `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "anyOf": [
    {
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "type": "object"
    }
  ],
  "description": "A line of an angle: an edge (a point on it [x, y, z], or {point} or {body, index}, with path?; also as {edge: an edge}), straight or round and seen edge-on; or {axis: a cylinder or cone face, with path?}, the face's axis, on a view that doesn't look along it."
}
```

#### Value pair 3: ` /$defs/DrawingDimensionCorner/description `

**0.61.0**

```json
"A corner: a point [x, y, z] in the design's frame, or {point}, {edges: [2 to 16 edges that meet there]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
```

**0.73.0**

```json
"A corner: a point [x, y, z] in the design's frame, or {point} (on a dimension measured horizontally, vertically or along a direction, a point where no corner is can be the outermost point of a circle or an arc that way, or the other way, saved as that edge), {edges: [2 to 16 edges that meet there, or one edge: its end that no other edge reaches, as a dome's tip on its axis]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), {midpoint: a straight edge} for its middle, {extreme: an edge that is a circle or an arc, side: \"low\" or \"high\"} for its point least far or farthest along a dimension's direction (horizontally, vertically or along a direction; only drawing.dimension.add and a set's new targets, and not on a section view), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
```

#### Value pair 6: ` /$defs/EndStyle `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "How dimension lines and leaders end: a filled, closed or open arrowhead, an oblique stroke, a dot, an open circle or none.",
  "enum": [
    "filled_arrow",
    "closed_arrow",
    "open_arrow",
    "oblique",
    "dot",
    "open_circle",
    "none"
  ],
  "type": "string"
}
```

#### Value pair 7: ` /$defs/FlatPlaceParam `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "A place on a flat pattern view's flat, by a point in the flat's own millimetres (as\n`sheet.flat_pattern` reports them, before the view's turn): the nearest of its kind.",
  "oneOf": [
    {
      "additionalProperties": false,
      "description": "A straight edge of the outline or of a cut-out that isn't round: a point on it.",
      "properties": {
        "edge": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "edge"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "description": "A bend line: its number in the bend table, or a point on it.",
      "properties": {
        "bend": {
          "$ref": "#/$defs/BendParam"
        }
      },
      "required": [
        "bend"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "description": "Where two straight edges meet.",
      "properties": {
        "corner": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "corner"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "description": "A round cut-out: its centre.",
      "properties": {
        "hole": {
          "items": {
            "format": "double",
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        }
      },
      "required": [
        "hole"
      ],
      "type": "object"
    }
  ]
}
```

#### Value pair 8: ` /$defs/KindParam/oneOf `

**0.61.0**

```json
[
  {
    "additionalProperties": false,
    "description": "The distance between two corners.",
    "properties": {
      "linear": {
        "additionalProperties": false,
        "properties": {
          "a": {
            "$ref": "#/$defs/DrawingDimensionCorner"
          },
          "b": {
            "$ref": "#/$defs/DrawingDimensionCorner"
          },
          "direction": {
            "description": "`aligned` (the default), `horizontal`, `vertical` or `{along: [x, y]}` on the view."
          },
          "reading": {
            "description": "`projected` (the default) or `true` (measured aligned).",
            "type": "string"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "type": "object"
      }
    },
    "required": [
      "linear"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A straight edge's length, or the length of the line a round edge the view sees edge-on draws.",
    "properties": {
      "length": {
        "additionalProperties": false,
        "properties": {
          "direction": true,
          "edge": {
            "$ref": "#/$defs/DrawingDimensionEdge"
          },
          "reading": {
            "type": "string"
          }
        },
        "required": [
          "edge"
        ],
        "type": "object"
      }
    },
    "required": [
      "length"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The angle between two edges' lines (straight edges, or round edges the view sees edge-on).",
    "properties": {
      "angle": {
        "additionalProperties": false,
        "properties": {
          "a": {
            "$ref": "#/$defs/DrawingDimensionEdge"
          },
          "b": {
            "$ref": "#/$defs/DrawingDimensionEdge"
          },
          "other_side": {
            "default": false,
            "description": "π minus the smaller angle.",
            "type": "boolean"
          },
          "reading": {
            "type": "string"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "type": "object"
      }
    },
    "required": [
      "angle"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A circle's or an arc's radius, on a view that sees it face on.",
    "properties": {
      "radial": {
        "additionalProperties": false,
        "properties": {
          "diameter": {
            "description": "Its diameter instead. By default, for a whole circle or an arc of half a turn or more.",
            "type": "boolean"
          },
          "edge": {
            "$ref": "#/$defs/DrawingDimensionEdge"
          }
        },
        "required": [
          "edge"
        ],
        "type": "object"
      }
    },
    "required": [
      "radial"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A whole cylinder's diameter between its two silhouettes, on a view that doesn't look along\nits axis.",
    "properties": {
      "cylinder": {
        "additionalProperties": false,
        "properties": {
          "face": {
            "$ref": "#/$defs/DrawingDimensionFace",
            "description": "A face on the cylinder."
          }
        },
        "required": [
          "face"
        ],
        "type": "object"
      }
    },
    "required": [
      "cylinder"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A sphere's size, on any view: SØ when the body's faces on it are the whole sphere, else SR\non the arc of its outline in the view that is on them.",
    "properties": {
      "sphere": {
        "additionalProperties": false,
        "properties": {
          "face": {
            "$ref": "#/$defs/DrawingDimensionFace",
            "description": "A face on the sphere."
          }
        },
        "required": [
          "face"
        ],
        "type": "object"
      }
    },
    "required": [
      "sphere"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A cone's included angle between its two silhouettes, on a view that doesn't look along its\naxis; foreshortened unless the view's plane holds the axis.",
    "properties": {
      "cone": {
        "additionalProperties": false,
        "properties": {
          "face": {
            "$ref": "#/$defs/DrawingDimensionFace",
            "description": "A face on the cone."
          }
        },
        "required": [
          "face"
        ],
        "type": "object"
      }
    },
    "required": [
      "cone"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The distance between a silhouette of one cylinder and a silhouette of another, as the view\nshows them; two of one cylinder make its `cylinder` dimension.",
    "properties": {
      "silhouettes": {
        "additionalProperties": false,
        "properties": {
          "a": {
            "$ref": "#/$defs/SilhouetteParam"
          },
          "b": {
            "$ref": "#/$defs/SilhouetteParam"
          },
          "direction": {
            "description": "As a linear dimension's; `aligned` (the default) is square to the silhouettes."
          }
        },
        "required": [
          "a",
          "b"
        ],
        "type": "object"
      }
    },
    "required": [
      "silhouettes"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The distance between two flat, parallel faces seen edge-on, or to the tangent of an outside\ncylinder or sphere.",
    "properties": {
      "faces": {
        "additionalProperties": false,
        "properties": {
          "a": {
            "$ref": "#/$defs/DrawingDimensionFace"
          },
          "b": {
            "$ref": "#/$defs/DrawingDimensionFace"
          },
          "direction": {
            "description": "As a linear dimension's; `aligned` (the default) is square to the faces."
          }
        },
        "required": [
          "a",
          "b"
        ],
        "type": "object"
      }
    },
    "required": [
      "faces"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A body's full width or height in the view, saved as a `faces` dimension between the flat\nfaces or cylinder or sphere tangents that bound it. If one whole cylinder or circle bounds\nboth sides, its diameter gives the overall size.",
    "properties": {
      "overall": {
        "additionalProperties": false,
        "properties": {
          "body": {
            "description": "The body's name.",
            "type": "string"
          },
          "direction": {
            "$ref": "#/$defs/OverallAxis",
            "description": "`horizontal` (its width, the default) or `vertical` (its height)."
          },
          "path": {
            "description": "The ids of the occurrences its body is placed through, from the top.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "required": [
          "body"
        ],
        "type": "object"
      }
    },
    "required": [
      "overall"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The distances from each point to the next, in order along one line as the view shows them.",
    "properties": {
      "chain": {
        "additionalProperties": false,
        "properties": {
          "direction": {
            "description": "As a linear dimension's; `aligned` (the default) is from the first point to the last."
          },
          "points": {
            "description": "3 to 64 corners.",
            "items": {
              "$ref": "#/$defs/DrawingDimensionCorner"
            },
            "type": "array"
          }
        },
        "required": [
          "points"
        ],
        "type": "object"
      }
    },
    "required": [
      "chain"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The distances from one origin to each target, in any order, along one line as the view shows\nthem: a dimension each, stacked.",
    "properties": {
      "baseline": {
        "additionalProperties": false,
        "properties": {
          "direction": {
            "description": "As a linear dimension's; `aligned` (the default) is from the origin to the last target."
          },
          "origin": {
            "$ref": "#/$defs/DrawingDimensionCorner",
            "description": "A corner or a hole's centre to measure from."
          },
          "targets": {
            "description": "2 to 64 corners.",
            "items": {
              "$ref": "#/$defs/DrawingDimensionCorner"
            },
            "type": "array"
          }
        },
        "required": [
          "origin",
          "targets"
        ],
        "type": "object"
      }
    },
    "required": [
      "baseline"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A baseline set's distances, each shown at the end of a leader from its target, the origin's\nas 0.",
    "properties": {
      "ordinate": {
        "additionalProperties": false,
        "properties": {
          "direction": {
            "description": "As a linear dimension's; `aligned` (the default) is from the origin to the last target."
          },
          "origin": {
            "$ref": "#/$defs/DrawingDimensionCorner",
            "description": "A corner or a hole's centre to measure from."
          },
          "targets": {
            "description": "1 to 64 corners.",
            "items": {
              "$ref": "#/$defs/DrawingDimensionCorner"
            },
            "type": "array"
          }
        },
        "required": [
          "origin",
          "targets"
        ],
        "type": "object"
      }
    },
    "required": [
      "ordinate"
    ],
    "type": "object"
  }
]
```

**0.73.0**

```json
[
  {
    "additionalProperties": false,
    "description": "The distance between two corners.",
    "properties": {
      "linear": {
        "additionalProperties": false,
        "properties": {
          "a": {
            "$ref": "#/$defs/DrawingDimensionCorner"
          },
          "b": {
            "$ref": "#/$defs/DrawingDimensionCorner"
          },
          "direction": {
            "description": "`aligned` (the default), `horizontal`, `vertical` or `{along: [x, y]}` on the view."
          },
          "reading": {
            "description": "`projected` (the default) or `true` (measured aligned).",
            "type": "string"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "type": "object"
      }
    },
    "required": [
      "linear"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A straight edge's length, or the length of the line a round edge the view sees edge-on draws.",
    "properties": {
      "length": {
        "additionalProperties": false,
        "properties": {
          "direction": true,
          "edge": {
            "$ref": "#/$defs/DrawingDimensionEdge"
          },
          "reading": {
            "type": "string"
          }
        },
        "required": [
          "edge"
        ],
        "type": "object"
      }
    },
    "required": [
      "length"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The angle between two lines: straight edges, round edges the view sees edge-on, or the axes\nof cylinder or cone faces.",
    "properties": {
      "angle": {
        "additionalProperties": false,
        "properties": {
          "a": {
            "$ref": "#/$defs/DrawingDimensionAngleLine"
          },
          "b": {
            "$ref": "#/$defs/DrawingDimensionAngleLine"
          },
          "other_side": {
            "default": false,
            "description": "π minus the smaller angle.",
            "type": "boolean"
          },
          "reading": {
            "type": "string"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "type": "object"
      }
    },
    "required": [
      "angle"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A circle's or an arc's radius, on a view that sees it face on.",
    "properties": {
      "radial": {
        "additionalProperties": false,
        "properties": {
          "diameter": {
            "description": "Its diameter instead. By default, for a whole circle or an arc of half a turn or more.",
            "type": "boolean"
          },
          "edge": {
            "$ref": "#/$defs/DrawingDimensionEdge"
          }
        },
        "required": [
          "edge"
        ],
        "type": "object"
      }
    },
    "required": [
      "radial"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A whole cylinder's diameter between its two silhouettes, on a view that doesn't look along\nits axis.",
    "properties": {
      "cylinder": {
        "additionalProperties": false,
        "properties": {
          "face": {
            "$ref": "#/$defs/DrawingDimensionFace",
            "description": "A face on the cylinder."
          }
        },
        "required": [
          "face"
        ],
        "type": "object"
      }
    },
    "required": [
      "cylinder"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A sphere's size, on any view: S⌀ when the body's faces on it are the whole sphere, else SR\non the arc of its outline in the view that is on them.",
    "properties": {
      "sphere": {
        "additionalProperties": false,
        "properties": {
          "face": {
            "$ref": "#/$defs/DrawingDimensionFace",
            "description": "A face on the sphere."
          }
        },
        "required": [
          "face"
        ],
        "type": "object"
      }
    },
    "required": [
      "sphere"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A cone's included angle between its two silhouettes, on a view that doesn't look along its\naxis; foreshortened unless the view's plane holds the axis.",
    "properties": {
      "cone": {
        "additionalProperties": false,
        "properties": {
          "face": {
            "$ref": "#/$defs/DrawingDimensionFace",
            "description": "A face on the cone."
          }
        },
        "required": [
          "face"
        ],
        "type": "object"
      }
    },
    "required": [
      "cone"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The radius of a torus's tube, the round of a round part's edge, on a view square to its\naxis: R on the arc of its outline in the view that is on the torus.",
    "properties": {
      "torus": {
        "additionalProperties": false,
        "properties": {
          "face": {
            "$ref": "#/$defs/DrawingDimensionFace",
            "description": "A face on the torus."
          }
        },
        "required": [
          "face"
        ],
        "type": "object"
      }
    },
    "required": [
      "torus"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The distance between a silhouette of one cylinder and a silhouette of another, as the view\nshows them; two of one cylinder make its `cylinder` dimension.",
    "properties": {
      "silhouettes": {
        "additionalProperties": false,
        "properties": {
          "a": {
            "$ref": "#/$defs/SilhouetteParam"
          },
          "b": {
            "$ref": "#/$defs/SilhouetteParam"
          },
          "direction": {
            "description": "As a linear dimension's; `aligned` (the default) is square to the silhouettes."
          }
        },
        "required": [
          "a",
          "b"
        ],
        "type": "object"
      }
    },
    "required": [
      "silhouettes"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The distance between two flat, parallel faces seen edge-on, or to the tangent of an outside\ncylinder or sphere.",
    "properties": {
      "faces": {
        "additionalProperties": false,
        "properties": {
          "a": {
            "$ref": "#/$defs/DrawingDimensionFace"
          },
          "b": {
            "$ref": "#/$defs/DrawingDimensionFace"
          },
          "direction": {
            "description": "As a linear dimension's; `aligned` (the default) is square to the faces."
          }
        },
        "required": [
          "a",
          "b"
        ],
        "type": "object"
      }
    },
    "required": [
      "faces"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A body's full width or height in the view, saved as a `faces` dimension between the flat\nfaces or cylinder or sphere tangents that bound it. If one whole cylinder or circle bounds\nboth sides, its diameter gives the overall size.",
    "properties": {
      "overall": {
        "additionalProperties": false,
        "properties": {
          "body": {
            "description": "The body's name.",
            "type": "string"
          },
          "direction": {
            "$ref": "#/$defs/OverallAxis",
            "description": "`horizontal` (its width, the default) or `vertical` (its height)."
          },
          "path": {
            "description": "The ids of the occurrences its body is placed through, from the top.",
            "items": {
              "format": "uint64",
              "minimum": 0,
              "type": "integer"
            },
            "type": "array"
          }
        },
        "required": [
          "body"
        ],
        "type": "object"
      }
    },
    "required": [
      "overall"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The distances from each point to the next, in order along one line as the view shows them.",
    "properties": {
      "chain": {
        "additionalProperties": false,
        "properties": {
          "direction": {
            "description": "As a linear dimension's; `aligned` (the default) is from the first point to the last."
          },
          "points": {
            "description": "3 to 64 corners.",
            "items": {
              "$ref": "#/$defs/DrawingDimensionCorner"
            },
            "type": "array"
          }
        },
        "required": [
          "points"
        ],
        "type": "object"
      }
    },
    "required": [
      "chain"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The distances from one origin to each target, in any order, along one line as the view shows\nthem: a dimension each, stacked.",
    "properties": {
      "baseline": {
        "additionalProperties": false,
        "properties": {
          "direction": {
            "description": "As a linear dimension's; `aligned` (the default) is from the origin to the last target."
          },
          "origin": {
            "$ref": "#/$defs/DrawingDimensionCorner",
            "description": "A corner or a hole's centre to measure from."
          },
          "targets": {
            "description": "2 to 64 corners.",
            "items": {
              "$ref": "#/$defs/DrawingDimensionCorner"
            },
            "type": "array"
          }
        },
        "required": [
          "origin",
          "targets"
        ],
        "type": "object"
      }
    },
    "required": [
      "baseline"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A baseline set's distances, each shown at the end of a leader from its target, the origin's\nas 0.",
    "properties": {
      "ordinate": {
        "additionalProperties": false,
        "properties": {
          "direction": {
            "description": "As a linear dimension's; `aligned` (the default) is from the origin to the last target."
          },
          "origin": {
            "$ref": "#/$defs/DrawingDimensionCorner",
            "description": "A corner or a hole's centre to measure from."
          },
          "targets": {
            "description": "1 to 64 corners.",
            "items": {
              "$ref": "#/$defs/DrawingDimensionCorner"
            },
            "type": "array"
          }
        },
        "required": [
          "origin",
          "targets"
        ],
        "type": "object"
      }
    },
    "required": [
      "ordinate"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "On a flat pattern view: the distance between two places of its body's flat, a corner or a\nhole's centre to another, a point to a line square to it, or across two parallel lines.",
    "properties": {
      "flat_distance": {
        "additionalProperties": false,
        "properties": {
          "a": {
            "$ref": "#/$defs/FlatPlaceParam"
          },
          "b": {
            "$ref": "#/$defs/FlatPlaceParam"
          },
          "direction": {
            "description": "As a linear dimension's; `aligned` (the default) is square to lines."
          }
        },
        "required": [
          "a",
          "b"
        ],
        "type": "object"
      }
    },
    "required": [
      "flat_distance"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "On a flat pattern view: the length of a straight edge or a bend line of its body's flat.",
    "properties": {
      "flat_length": {
        "additionalProperties": false,
        "properties": {
          "direction": {
            "description": "As a linear dimension's."
          },
          "line": {
            "$ref": "#/$defs/FlatPlaceParam",
            "description": "An edge or a bend."
          }
        },
        "required": [
          "line"
        ],
        "type": "object"
      }
    },
    "required": [
      "flat_length"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "On a flat pattern view: a round cut-out's diameter, or its radius.",
    "properties": {
      "flat_radial": {
        "additionalProperties": false,
        "properties": {
          "diameter": {
            "description": "Its diameter (the default), or with `false` its radius.",
            "type": "boolean"
          },
          "hole": {
            "$ref": "#/$defs/FlatPlaceParam",
            "description": "A hole."
          }
        },
        "required": [
          "hole"
        ],
        "type": "object"
      }
    },
    "required": [
      "flat_radial"
    ],
    "type": "object"
  }
]
```

#### Value pair 11: ` /properties/fraction_denominator `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "For `fractional_inch`: 2, 4, 8, 16, 32 or 64, the fraction its length is rounded to (16 when\nnot given, or the drawing's when the drawing is fractional too).",
  "format": "uint8",
  "maximum": 255,
  "minimum": 0,
  "type": "integer"
}
```

#### Value pair 14: ` /properties/offset_mm/description `

**0.61.0**

```json
"The dimension line's distance on paper from what it measures, in millimetres; the sign says\non which side."
```

**0.73.0**

```json
"The dimension line's distance on paper from what it measures, in millimetres; the sign says\non which side. New `faces` dimensions (including `overall` measured between faces)\nclear the farther end on that side. The saved offset is measured from the ends' midpoint."
```

#### Value pair 18: ` /properties/text_to_mm/description `

**0.61.0**

```json
"Where its text's centre goes, in paper mm from the sheet's lower-left corner, as edit's drag\ntakes it: it sets `offset_mm` and `text`, so the Dimension tool places a new one where the\npointer is."
```

**0.73.0**

```json
"Where its text's centre goes, in paper mm from the sheet's lower-left corner, as edit's drag\ntakes it: it sets `offset_mm` and `text`, so the Dimension tool places a new one where the\npointer is. For `cylinder`, `faces` and `silhouettes` dimensions, a drag can refuse a line\nbetween the measured ends."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /$defs/ArrowResult/properties/end ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/LineEnd"}, {"type": "null"}], "description": "The end of its dimension line it is at, whose style is the dimension's `first_end` or\n`second_end`; none for a note's."} `` |
| ` /$defs/EndStyle ` | See value pair 2 | See value pair 2 |
| ` /$defs/LineEnd ` | See value pair 3 | See value pair 3 |
| ` /properties/first_end ` | **Not present** | ` {"$ref": "#/$defs/EndStyle", "description": "How its dimension lines end at the first thing it measures from: its own end style there,\nelse its sheet's."} ` |
| ` /properties/second_end ` | **Not present** | ` {"$ref": "#/$defs/EndStyle", "description": "How its dimension lines end at the other end: its own end style there, else its sheet's."} ` |
| ` /required ` | ` ["dimension", "view", "record", "status", "exact"] ` | ` ["dimension", "view", "record", "first_end", "second_end", "status", "exact"] ` |

#### Value pair 2: ` /$defs/EndStyle `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "How dimension lines and leaders end: a filled, closed or open arrowhead, an oblique stroke, a dot, an open circle or none.",
  "enum": [
    "filled_arrow",
    "closed_arrow",
    "open_arrow",
    "oblique",
    "dot",
    "open_circle",
    "none"
  ],
  "type": "string"
}
```

#### Value pair 3: ` /$defs/LineEnd `

**0.61.0**

Not present.

**0.73.0**

```json
{
  "description": "Which end of a dimension line an arrow is at, by what the dimension measures and not by where it\nis drawn: the first is at the first thing it names (a baseline set's origin, the link's earlier\npoint in a chain), and on a radius or a diameter at the rim nearest its text.",
  "enum": [
    "first",
    "second"
  ],
  "type": "string"
}
```

Native metadata comparison only; runtime compatibility is not verified.
