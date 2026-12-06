{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "construct.point.edge_plane — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-construct.point.edge_plane.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/construct.point.edge_plane.md)

[Current command](../commands/construct.point.edge_plane.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/GeoRef/anyOf ` | See value pair 1 | See value pair 1 |
| ` /properties/edge/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/GeoRef/anyOf `

**0.54.1**

```json
[
  {
    "properties": {
      "type": {
        "enum": [
          "point",
          "datum",
          "origin",
          "vertex",
          "edge",
          "face",
          "plane",
          "world",
          "axis",
          "construct_point",
          "sketch_point",
          "sketch_curve",
          "snap"
        ]
      }
    },
    "required": [
      "type"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "face": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "edge": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "edge"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "vertex": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "vertex"
    ],
    "type": "object"
  },
  {
    "anyOf": [
      {
        "properties": {
          "point": {
            "type": "string"
          }
        },
        "required": [
          "point"
        ]
      },
      {
        "properties": {
          "curve": {
            "type": "string"
          }
        },
        "required": [
          "curve"
        ]
      }
    ],
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        }
      ]
    },
    "properties": {
      "sketch": {
        "$ref": "#/$defs/SketchRef"
      }
    },
    "required": [
      "sketch"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        }
      ]
    },
    "properties": {
      "point": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "point"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        }
      ]
    },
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
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        },
        {
          "required": [
            "plane"
          ]
        }
      ]
    },
    "properties": {
      "axis": {
        "type": "string"
      }
    },
    "required": [
      "axis"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        },
        {
          "required": [
            "plane"
          ]
        }
      ]
    },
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
    "type": "string"
  }
]
```

**0.56.0**

```json
[
  {
    "properties": {
      "type": {
        "enum": [
          "point",
          "datum",
          "origin",
          "vertex",
          "edge",
          "face",
          "plane",
          "world",
          "axis",
          "construct_point",
          "sketch_point",
          "sketch_curve",
          "sketch_plane",
          "snap"
        ]
      }
    },
    "required": [
      "type"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "face": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "face"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "edge": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "edge"
    ],
    "type": "object"
  },
  {
    "not": {
      "required": [
        "type"
      ]
    },
    "properties": {
      "vertex": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "vertex"
    ],
    "type": "object"
  },
  {
    "anyOf": [
      {
        "properties": {
          "point": {
            "type": "string"
          }
        },
        "required": [
          "point"
        ]
      },
      {
        "properties": {
          "curve": {
            "type": "string"
          }
        },
        "required": [
          "curve"
        ]
      }
    ],
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        }
      ]
    },
    "properties": {
      "sketch": {
        "$ref": "#/$defs/SketchRef"
      }
    },
    "required": [
      "sketch"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        }
      ]
    },
    "properties": {
      "point": {
        "$ref": "#/$defs/Point3"
      }
    },
    "required": [
      "point"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        }
      ]
    },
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
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        },
        {
          "required": [
            "plane"
          ]
        }
      ]
    },
    "properties": {
      "axis": {
        "type": "string"
      }
    },
    "required": [
      "axis"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
          "required": [
            "type"
          ]
        },
        {
          "required": [
            "sketch"
          ]
        },
        {
          "required": [
            "plane"
          ]
        }
      ]
    },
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
    "type": "string"
  }
]
```

#### Value pair 2: ` /properties/edge/description `

**0.54.1**

```json
"The line: a straight edge, a sketch line, X, Y, Z or a construction axis (a circular edge\nor a cylinder, cone or torus face gives its axis), not parallel to the plane."
```

**0.56.0**

```json
"The line: a straight edge, a sketch line, X, Y, Z or a construction axis (a circular edge\nor a cylinder, cone or torus face gives its axis), not parallel to the plane. Or a curve (a\nsketch arc, circle or spline, or another curved model edge) that meets the plane at one point."
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/note ` | **Not present** | ` {"description": "An informational message when a hole's start moved to the first face.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
