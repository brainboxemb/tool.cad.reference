{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "solid.revolve — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-solid.revolve.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/solid.revolve.md)

[Current command](../commands/solid.revolve.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/RevolveAxis/anyOf ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/RevolveAxis/anyOf `

**0.49.0**

```json
[
  {
    "type": "string"
  },
  {
    "properties": {
      "axis": {
        "enum": [
          "X",
          "Y",
          "Z"
        ]
      },
      "type": {
        "enum": [
          "world"
        ]
      }
    },
    "required": [
      "type",
      "axis"
    ],
    "type": "object"
  },
  {
    "properties": {
      "curve": {
        "type": "string"
      },
      "sketch": {
        "$ref": "#/$defs/IdOrName"
      }
    },
    "required": [
      "curve"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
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
            },
            {
              "properties": {
                "type": {
                  "enum": [
                    "edge",
                    "face"
                  ]
                }
              },
              "required": [
                "type"
              ]
            }
          ]
        },
        {
          "properties": {
            "type": {
              "enum": [
                "world"
              ]
            }
          },
          "required": [
            "type"
          ]
        }
      ]
    },
    "properties": {
      "dir": {
        "$ref": "#/$defs/Point3"
      },
      "origin": {
        "$ref": "#/$defs/PointExpr3"
      }
    },
    "required": [
      "dir"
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
    "properties": {
      "type": {
        "enum": [
          "edge",
          "face"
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

**0.50.0**

```json
[
  {
    "type": "string"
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
      "axis": {
        "enum": [
          "x",
          "y"
        ]
      },
      "type": {
        "enum": [
          "sketch_axis"
        ]
      }
    },
    "required": [
      "type",
      "axis"
    ],
    "type": "object"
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
      "axis": {
        "enum": [
          "X",
          "Y",
          "Z"
        ]
      },
      "type": {
        "enum": [
          "world"
        ]
      }
    },
    "required": [
      "type",
      "axis"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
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
        {
          "properties": {
            "type": {
              "enum": [
                "edge",
                "face",
                "sketch_axis",
                "world"
              ]
            }
          },
          "required": [
            "type"
          ]
        }
      ]
    },
    "properties": {
      "curve": {
        "type": "string"
      },
      "sketch": {
        "$ref": "#/$defs/IdOrName"
      }
    },
    "required": [
      "curve"
    ],
    "type": "object"
  },
  {
    "not": {
      "anyOf": [
        {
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
        {
          "properties": {
            "type": {
              "enum": [
                "edge",
                "face",
                "sketch_axis",
                "world"
              ]
            }
          },
          "required": [
            "type"
          ]
        }
      ]
    },
    "properties": {
      "dir": {
        "$ref": "#/$defs/Point3"
      },
      "origin": {
        "$ref": "#/$defs/PointExpr3"
      }
    },
    "required": [
      "dir"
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
    "properties": {
      "type": {
        "enum": [
          "edge",
          "face"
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

Native metadata comparison only; runtime compatibility is not verified.
