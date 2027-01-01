{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/schema-drawing.dimension.add.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.add.md)

## Input: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/DrawingDimensionCorner/description ` | See value pair 1 | See value pair 1 |
| ` /$defs/KindParam/oneOf ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/DrawingDimensionCorner/description `

**0.77.0**

```json
"A corner: a point [x, y, z] in the design's frame, or {point} (on a dimension measured horizontally, vertically or along a direction, a point where no corner is can be the outermost point of a circle or an arc that way, or the other way, saved as that edge), {edges: [2 to 16 edges that meet there, or one edge: its end that no other edge reaches, as a dome's tip on its axis]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), {midpoint: a straight edge} for its middle, {extreme: an edge that is a circle or an arc, side: \"low\" or \"high\"} for its point least far or farthest along a dimension's direction (horizontally, vertically or along a direction; only drawing.dimension.add and a set's new targets, and not on a section view), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
```

**0.79.0**

```json
"A corner: a point [x, y, z] in the design's frame, or {point} (on a dimension measured horizontally, vertically or along a direction, a point where no corner is can be the outermost point of a circle, an arc or another curved edge that way, or the other way, saved as that edge), {edges: [2 to 16 edges that meet there, or one edge: its end that no other edge reaches, as a dome's tip on its axis]}, {centre: an edge that is a circle or an arc} for its centre (a hole's), {midpoint: a straight edge} for its middle, {extreme: an edge that is a circle, an arc or another curve, side: \"low\" or \"high\"} for its point least far or farthest along a dimension's direction (horizontally, vertically or along a direction; only drawing.dimension.add and a set's new targets, and not on a section view), or {intersection: {a, b}} for the virtual sharp where two lines meet (each line {edge: an edge} or {axis: a cylinder or cone face}, with its own path?), with path? as an edge's."
```

#### Value pair 2: ` /$defs/KindParam/oneOf `

**0.77.0**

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
    "description": "A pitch circle's diameter (a PCD), by the circle's id: a centre circle on the same view. It\nfollows the holes the circle goes through, and is lost while the circle is deleted. Its text\nstarts as the drawing's text for new ones (`drawing.center_style.set`'s `pitch_text`, by\ndefault `{value} PCD`) unless `override_text` gives one.",
    "properties": {
      "pitch": {
        "additionalProperties": false,
        "properties": {
          "circle": {
            "$ref": "#/$defs/DrawingCentreCircleId"
          },
          "diameter": {
            "description": "Its radius instead, with false.",
            "type": "boolean"
          }
        },
        "required": [
          "circle"
        ],
        "type": "object"
      }
    },
    "required": [
      "pitch"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The distance between two ends, where either may be a centre mark, a centre line or its end,\nor a pitch circle's centre, of the same view, by id. It follows the model through them, and\nis lost while one is deleted. To a line (a centre line or a straight edge) it is square to\nthe line, so only `aligned` and `projected`; two lines must be parallel.",
    "properties": {
      "centres": {
        "additionalProperties": false,
        "properties": {
          "a": {
            "$ref": "#/$defs/CentreEndParam"
          },
          "b": {
            "$ref": "#/$defs/CentreEndParam"
          },
          "direction": {
            "description": "As a linear dimension's; `aligned` (the default) is from `a` to `b`, or square to a line."
          },
          "reading": {
            "description": "As a linear dimension's.",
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
      "centres"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The angle between two lines, where either may be a centre line or a pitch circle's radius\nthrough one of its holes, of the same view, by id: as `angle` between lines; between two\nradii of one pitch circle, the angle at its centre from one hole to the other.",
    "properties": {
      "centre_angle": {
        "additionalProperties": false,
        "properties": {
          "a": {
            "$ref": "#/$defs/AngleLineParam"
          },
          "b": {
            "$ref": "#/$defs/AngleLineParam"
          },
          "other_side": {
            "default": false,
            "description": "π minus the smaller angle between two lines; not for two radii.",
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
      "centre_angle"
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
            "description": "3 to 64 corners or centre annotations.",
            "items": {
              "$ref": "#/$defs/DrawingDimensionSetPoint"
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
            "$ref": "#/$defs/DrawingDimensionSetPoint",
            "description": "A corner, a hole's centre or a centre annotation to measure from."
          },
          "targets": {
            "description": "2 to 64 corners or centre annotations.",
            "items": {
              "$ref": "#/$defs/DrawingDimensionSetPoint"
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
            "$ref": "#/$defs/DrawingDimensionSetPoint",
            "description": "A corner, a hole's centre or a centre annotation to measure from."
          },
          "targets": {
            "description": "1 to 64 corners or centre annotations.",
            "items": {
              "$ref": "#/$defs/DrawingDimensionSetPoint"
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

**0.79.0**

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
          },
          "linear": {
            "description": "A diameter shown as a linear dimension running this way (`horizontal`, `vertical` or\n`{\"along\": [x, y]}`), its extension lines from the circle's two sides. Left out: a leader."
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
    "description": "A pitch circle's diameter (a PCD), by the circle's id: a centre circle on the same view. It\nfollows the holes the circle goes through, and is lost while the circle is deleted. Its text\nstarts as the drawing's text for new ones (`drawing.center_style.set`'s `pitch_text`, by\ndefault `{value} PCD`) unless `override_text` gives one.",
    "properties": {
      "pitch": {
        "additionalProperties": false,
        "properties": {
          "circle": {
            "$ref": "#/$defs/DrawingCentreCircleId"
          },
          "diameter": {
            "description": "Its radius instead, with false.",
            "type": "boolean"
          }
        },
        "required": [
          "circle"
        ],
        "type": "object"
      }
    },
    "required": [
      "pitch"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The distance between two ends, where either may be a centre mark, a centre line or its end,\nor a pitch circle's centre, of the same view, by id. It follows the model through them, and\nis lost while one is deleted. To a line (a centre line or a straight edge) it is square to\nthe line, so only `aligned` and `projected`; two lines must be parallel.",
    "properties": {
      "centres": {
        "additionalProperties": false,
        "properties": {
          "a": {
            "$ref": "#/$defs/CentreEndParam"
          },
          "b": {
            "$ref": "#/$defs/CentreEndParam"
          },
          "direction": {
            "description": "As a linear dimension's; `aligned` (the default) is from `a` to `b`, or square to a line."
          },
          "reading": {
            "description": "As a linear dimension's.",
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
      "centres"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "The angle between two lines, where either may be a centre line or a pitch circle's radius\nthrough one of its holes, of the same view, by id: as `angle` between lines; between two\nradii of one pitch circle, the angle at its centre from one hole to the other.",
    "properties": {
      "centre_angle": {
        "additionalProperties": false,
        "properties": {
          "a": {
            "$ref": "#/$defs/AngleLineParam"
          },
          "b": {
            "$ref": "#/$defs/AngleLineParam"
          },
          "other_side": {
            "default": false,
            "description": "π minus the smaller angle between two lines; not for two radii.",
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
      "centre_angle"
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
            "description": "3 to 64 corners or centre annotations.",
            "items": {
              "$ref": "#/$defs/DrawingDimensionSetPoint"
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
            "$ref": "#/$defs/DrawingDimensionSetPoint",
            "description": "A corner, a hole's centre or a centre annotation to measure from."
          },
          "targets": {
            "description": "2 to 64 corners or centre annotations.",
            "items": {
              "$ref": "#/$defs/DrawingDimensionSetPoint"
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
            "$ref": "#/$defs/DrawingDimensionSetPoint",
            "description": "A corner, a hole's centre or a centre annotation to measure from."
          },
          "targets": {
            "description": "1 to 64 corners or centre annotations.",
            "items": {
              "$ref": "#/$defs/DrawingDimensionSetPoint"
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

## Output: modified

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` /$defs/FollowedResult ` | See value pair 1 | See value pair 1 |
| ` /$defs/RoleParam ` | **Not present** | ` {"description": "A dimension's role.", "enum": ["normal", "auxiliary", "exact"], "type": "string"} ` |
| ` /properties/followed ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/FollowedResult `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "description": "What the sketch dimension a dimension follows says beside its value.",
  "properties": {
    "finished_sketch": {
      "description": "Name of the sketch finished before this edit started.",
      "type": "string"
    },
    "role": {
      "$ref": "#/$defs/RoleParam",
      "description": "`normal`, `auxiliary` or `exact`."
    },
    "tolerance": {
      "description": "The tolerance beside the value this reads: deviations and limits in mm, or radians for an angle."
    }
  },
  "required": [
    "role"
  ],
  "type": "object"
}
```

#### Value pair 3: ` /properties/followed `

**0.77.0**

Not present.

**0.79.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/FollowedResult"
    },
    {
      "type": "null"
    }
  ],
  "description": "The tolerance and role of the sketch dimension it was brought in from (`record.tolerance_from`),\nwhen that one has any and this still reads its value: shown unless the record has its own."
}
```

Native metadata comparison only; runtime compatibility is not verified.
