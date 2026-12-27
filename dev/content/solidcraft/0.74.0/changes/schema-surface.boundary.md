{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "surface.boundary — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/schema-surface.boundary.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.boundary.md)

## Input: modified

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` /properties/omit_construction ` | **Not present** | ` {"default": null, "description": "Default true: a construction curve is not a side of the patch. False keeps one as a side,\nas boundaries saved before it keep.", "type": ["boolean", "null"]} ` |
| ` /properties/u/items/anyOf ` | See value pair 2 | See value pair 2 |
| ` /properties/v/items/anyOf ` | See value pair 3 | See value pair 3 |

#### Value pair 2: ` /properties/u/items/anyOf `

**0.73.0**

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
        "description": "With g1 or g2: the tangent strength, a factor on the length of the surface's tangent across the curve (default 1, the step to the next curve; less turns sooner after the edge, more follows the face further). A number from 0.1 to 3 or an expression."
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

**0.74.0**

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

#### Value pair 3: ` /properties/v/items/anyOf `

**0.73.0**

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
        "description": "With g1 or g2: the tangent strength, a factor on the length of the surface's tangent across the curve (default 1, the step to the next curve; less turns sooner after the edge, more follows the face further). A number from 0.1 to 3 or an expression."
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

**0.74.0**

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

Native metadata comparison only; runtime compatibility is not verified.
