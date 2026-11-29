{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.dimension.add — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/schema-drawing.dimension.add.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.dimension.add.md)

[Current command](../commands/drawing.dimension.add.md)

## Input: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/KindParam/oneOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/KindParam/oneOf `

**0.45.0**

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
    "description": "A straight edge's length.",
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
  }
]
```

**0.48.1**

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
  }
]
```

## Output: modified

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` /$defs/ArrowResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/CandidateResult/oneOf ` | See value pair 2 | See value pair 2 |
| ` /$defs/DimensionLayoutResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /$defs/MemberResult/properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/finished_sketch ` | **Not present** | ` {"description": "Name of the sketch finished before this edit started.", "type": "string"} ` |
| ` /properties/measured_text ` | **Not present** | ` {"description": "Its measured number as it reads with no text of its own, whenever it is measured: what a\ndimension whose text hides it would show again.", "type": ["string", "null"]} ` |
| ` /properties/text/description ` | ` "What it shows: the text given, else the number in the drawing's units; none for a chain,\nwhich shows its members'." ` | `` "What it shows: its text with `{value}` filled in, else the number in the drawing's units;\nnone for a chain, which shows its members'." `` |

#### Value pair 2: ` /$defs/CandidateResult/oneOf `

**0.45.0**

```json
[
  {
    "additionalProperties": false,
    "description": "An edge, as `{body, index}` names it.",
    "properties": {
      "edge": {
        "properties": {
          "body": {
            "type": "string"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "body",
          "index"
        ],
        "type": "object"
      }
    },
    "required": [
      "edge"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A point where the named edges meet, in the design's frame.",
    "properties": {
      "corner": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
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
    "description": "A face, as `{body, index}` names it.",
    "properties": {
      "face": {
        "properties": {
          "body": {
            "type": "string"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "body",
          "index"
        ],
        "type": "object"
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  }
]
```

**0.48.1**

```json
[
  {
    "additionalProperties": false,
    "description": "An edge, as `{body, index}` names it.",
    "properties": {
      "edge": {
        "properties": {
          "body": {
            "type": "string"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "body",
          "index"
        ],
        "type": "object"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "edge"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A point where the named edges meet, in the design's frame.",
    "properties": {
      "corner": {
        "items": {
          "format": "double",
          "type": "number"
        },
        "maxItems": 3,
        "minItems": 3,
        "type": "array"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "corner"
    ],
    "type": "object"
  },
  {
    "additionalProperties": false,
    "description": "A face, as `{body, index}` names it.",
    "properties": {
      "face": {
        "properties": {
          "body": {
            "type": "string"
          },
          "index": {
            "format": "uint",
            "minimum": 0,
            "type": "integer"
          }
        },
        "required": [
          "body",
          "index"
        ],
        "type": "object"
      },
      "finished_sketch": {
        "description": "Name of the sketch finished before this edit started.",
        "type": "string"
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
