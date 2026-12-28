{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.dimension.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/schema-drawing.dimension.add.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.add.md)

## Input: modified

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` /$defs/AngleLineParam ` | See value pair 1 | See value pair 1 |
| ` /$defs/CentreEndParam ` | See value pair 2 | See value pair 2 |
| ` /$defs/DrawingCentreCircleId ` | **Not present** | ` {"description": "Centre circle id, in lowercase Crockford base32", "pattern": "^[0-9a-hjkmnp-tv-z]{13}$", "type": "string"} ` |
| ` /$defs/DrawingCentreLineId ` | **Not present** | ` {"description": "Centre line id, in lowercase Crockford base32", "pattern": "^[0-9a-hjkmnp-tv-z]{13}$", "type": "string"} ` |
| ` /$defs/DrawingCentreMarkId ` | **Not present** | ` {"description": "Centre mark id, in lowercase Crockford base32", "pattern": "^[0-9a-hjkmnp-tv-z]{13}$", "type": "string"} ` |
| ` /$defs/DrawingDimensionSetPoint ` | See value pair 6 | See value pair 6 |
| ` /$defs/KindParam/oneOf ` | See value pair 7 | See value pair 7 |
| ` /$defs/SecondUnitChoice ` | See value pair 8 | See value pair 8 |
| ` /properties/alternate_unit ` | **Not present** | `` {"anyOf": [{"$ref": "#/$defs/SecondUnitChoice"}, {"type": "null"}], "description": "Its second unit (#22084): `drawing` (the default), `none`, or `{unit, decimals, place}`."} `` |

#### Value pair 1: ` /$defs/AngleLineParam `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "description": "One line of an angle between centre lines, as `drawing.dimension.add` takes it.",
  "oneOf": [
    {
      "additionalProperties": false,
      "description": "A centre line, by its id.",
      "properties": {
        "line": {
          "$ref": "#/$defs/DrawingCentreLineId"
        }
      },
      "required": [
        "line"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "description": "A straight model edge, as the line it lies on.",
      "properties": {
        "edge": {
          "$ref": "#/$defs/DrawingDimensionEdge"
        }
      },
      "required": [
        "edge"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "description": "A pitch circle's radius through one of its holes: `hole` is the hole's number among the\ncircle's, from 0, as `drawing.center_circle.inspect` lists them.",
      "properties": {
        "radius": {
          "additionalProperties": false,
          "properties": {
            "circle": {
              "$ref": "#/$defs/DrawingCentreCircleId"
            },
            "hole": {
              "format": "uint",
              "minimum": 0,
              "type": "integer"
            }
          },
          "required": [
            "circle",
            "hole"
          ],
          "type": "object"
        }
      },
      "required": [
        "radius"
      ],
      "type": "object"
    }
  ]
}
```

#### Value pair 2: ` /$defs/CentreEndParam `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "description": "One end of a dimension between centres, as `drawing.dimension.add` takes it.",
  "oneOf": [
    {
      "additionalProperties": false,
      "description": "A centre mark's centre, by the mark's id.",
      "properties": {
        "mark": {
          "$ref": "#/$defs/DrawingCentreMarkId"
        }
      },
      "required": [
        "mark"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "description": "One of a centre line's own ends: `a` or `b`, as `drawing.center_line.edit` names them.",
      "properties": {
        "line_end": {
          "additionalProperties": false,
          "properties": {
            "end": {
              "type": "string"
            },
            "line": {
              "$ref": "#/$defs/DrawingCentreLineId"
            }
          },
          "required": [
            "line",
            "end"
          ],
          "type": "object"
        }
      },
      "required": [
        "line_end"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "description": "A centre line, by its id: measured square to it.",
      "properties": {
        "line": {
          "$ref": "#/$defs/DrawingCentreLineId"
        }
      },
      "required": [
        "line"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "description": "A pitch circle's centre, by the circle's id.",
      "properties": {
        "circle": {
          "$ref": "#/$defs/DrawingCentreCircleId"
        }
      },
      "required": [
        "circle"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "description": "A model point, as a linear dimension's corner.",
      "properties": {
        "point": {
          "$ref": "#/$defs/DrawingDimensionCorner"
        }
      },
      "required": [
        "point"
      ],
      "type": "object"
    },
    {
      "additionalProperties": false,
      "description": "A straight model edge, measured square to the line it lies on.",
      "properties": {
        "edge": {
          "$ref": "#/$defs/DrawingDimensionEdge"
        }
      },
      "required": [
        "edge"
      ],
      "type": "object"
    }
  ]
}
```

#### Value pair 6: ` /$defs/DrawingDimensionSetPoint `

**0.74.0**

Not present.

**0.75.0**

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
  "description": "A chain's point or a set's origin or target: a corner as a linear dimension takes one, or a centre annotation of the view by its id: {mark} for a centre mark's centre, {line_end: {line, end: `a` or `b`}} for a centre line's own end, or {circle} for a pitch circle's centre."
}
```

#### Value pair 7: ` /$defs/KindParam/oneOf `

**0.74.0**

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

**0.75.0**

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

#### Value pair 8: ` /$defs/SecondUnitChoice `

**0.74.0**

Not present.

**0.75.0**

```json
{
  "oneOf": [
    {
      "enum": [
        "drawing",
        "none"
      ],
      "type": "string"
    },
    {
      "additionalProperties": false,
      "properties": {
        "decimals": {
          "maximum": 8,
          "minimum": 0,
          "type": "integer"
        },
        "place": {
          "description": "after the first value, in brackets, or on a line under it",
          "enum": [
            "brackets",
            "below"
          ],
          "type": "string"
        },
        "unit": {
          "description": "a length unit, such as in or mm",
          "type": "string"
        }
      },
      "required": [
        "unit",
        "decimals",
        "place"
      ],
      "type": "object"
    }
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
