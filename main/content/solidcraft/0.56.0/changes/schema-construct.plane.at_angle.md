{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "construct.plane.at_angle — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-construct.plane.at_angle.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/construct.plane.at_angle.md)

[Current command](../commands/construct.plane.at_angle.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/GeoRef/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/PlaneAxis ` | See value pair 2 | See value pair 2 |
| ` /description ` | `` "Add a construction plane: `base` turned by `angle` about an axis." `` | `` "Add a construction plane: `base` turned by `angle` about an axis, or a plane through one line\nturned about it." `` |
| ` /properties/axis/$ref ` | ` "#/$defs/AxisLine" ` | ` "#/$defs/PlaneAxis" ` |
| ` /properties/axis/description ` | ` "The axis it turns about. A picked edge's or face's axis points the way its largest\ncomponent is positive." ` | `` "The axis it turns about. A picked edge's or face's axis points the way its largest\ncomponent is positive. A sketch line `{sketch, curve}` only with no `base`." `` |
| ` /properties/base/description ` | See value pair 6 | See value pair 6 |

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

#### Value pair 2: ` /$defs/PlaneAxis `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/AxisLine"
    },
    {
      "not": {
        "anyOf": [
          {
            "required": [
              "edge"
            ]
          },
          {
            "required": [
              "face"
            ]
          }
        ]
      },
      "properties": {
        "curve": {
          "type": "string"
        },
        "sketch": {
          "$ref": "#/$defs/SketchRef"
        }
      },
      "required": [
        "sketch",
        "curve"
      ],
      "type": "object"
    },
    {
      "properties": {
        "type": {
          "enum": [
            "sketch_curve"
          ]
        }
      },
      "required": [
        "type"
      ],
      "type": "object"
    }
  ],
  "description": "An axis as AxisLine reads it, or a line of a sketch ({\"sketch\": id or name, \"curve\": its id}, or as saved: {\"type\": \"sketch_curve\", \"sketch\", \"curve\"}), which the plane goes through when no `base` is given."
}
```

#### Value pair 6: ` /properties/base/description `

**0.54.1**

```json
"The plane to turn. Omitted with a body edge as `axis`: a flat face that meets the edge, so\nthe plane goes through the edge and `angle` is measured from that face (#20233)."
```

**0.56.0**

```json
"The plane to turn. Omitted with a body edge as `axis`: a flat face that meets the edge, so\nthe plane goes through the edge and `angle` is measured from that face (#20233). Omitted with\na sketch line as `axis`: the plane goes through the line, square to its sketch at 0 (#17274)."
```

## Output: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /properties/note ` | **Not present** | ` {"description": "An informational message when a hole's start moved to the first face.", "type": ["string", "null"]} ` |

Native metadata comparison only; runtime compatibility is not verified.
