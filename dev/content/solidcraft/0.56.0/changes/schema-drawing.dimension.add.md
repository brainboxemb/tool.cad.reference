{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "drawing.dimension.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-drawing.dimension.add.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/drawing.dimension.add.md)

[Current command](../commands/drawing.dimension.add.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/KindParam/oneOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/KindParam/oneOf `

**0.54.1**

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
    "description": "The angle between two straight edges' lines.",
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
    "description": "The distance between two flat, parallel faces, on a view that sees both edge-on.",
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
    "description": "A body's overall width or height in the view, rounded corners included: between the two\nflat faces that bound it along the view's horizontal or vertical (saved as a `faces`\ndimension).",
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

**0.56.0**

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
    "description": "The distance between two flat, parallel faces, on a view that sees both edge-on.",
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
    "description": "A body's overall width or height in the view, rounded corners included: between the two\nflat faces that bound it along the view's horizontal or vertical (saved as a `faces`\ndimension).",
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

Native metadata comparison only; runtime compatibility is not verified.
