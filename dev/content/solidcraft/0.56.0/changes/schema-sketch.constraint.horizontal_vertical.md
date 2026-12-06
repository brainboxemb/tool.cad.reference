{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.constraint.horizontal_vertical — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.constraint.horizontal_vertical.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.constraint.horizontal_vertical.md)

[Current command](../commands/sketch.constraint.horizontal_vertical.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/AlignPoint/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/AlignPoint/description ` | ` "A sketch point by its id, or a line's middle {\"midpoint\": line_id} (it reuses the point a Midpoint constraint ties there, or makes one)." ` | ` "A sketch point by its id, a model vertex or external sketch point (projected into the sketch first), or a line's middle {\"midpoint\": line_id} (it reuses the point a Midpoint constraint ties there, or makes one)." ` |
| ` /$defs/Point3 ` | See value pair 3 | See value pair 3 |

#### Value pair 1: ` /$defs/AlignPoint/anyOf `

**0.54.1**

```json
[
  {
    "type": "string"
  },
  {
    "properties": {
      "midpoint": {
        "type": "string"
      }
    },
    "required": [
      "midpoint"
    ],
    "type": "object"
  }
]
```

**0.56.0**

```json
[
  {
    "type": "string"
  },
  {
    "anyOf": [
      {
        "required": [
          "vertex"
        ]
      },
      {
        "required": [
          "sketch",
          "point"
        ]
      }
    ],
    "properties": {
      "body": {
        "type": "string"
      },
      "point": {
        "type": "string"
      },
      "sketch": {
        "$ref": "#/$defs/SketchKey"
      },
      "vertex": {
        "$ref": "#/$defs/Point3"
      }
    },
    "type": "object"
  },
  {
    "properties": {
      "midpoint": {
        "type": "string"
      }
    },
    "required": [
      "midpoint"
    ],
    "type": "object"
  },
  {
    "properties": {
      "midpoint": {
        "anyOf": [
          {
            "required": [
              "edge"
            ]
          },
          {
            "required": [
              "sketch",
              "curve"
            ]
          }
        ],
        "properties": {
          "body": {
            "type": "string"
          },
          "curve": {
            "type": "string"
          },
          "edge": {
            "$ref": "#/$defs/Point3"
          },
          "sketch": {
            "$ref": "#/$defs/SketchKey"
          }
        },
        "type": "object"
      }
    },
    "required": [
      "midpoint"
    ],
    "type": "object"
  }
]
```

#### Value pair 3: ` /$defs/Point3 `

**0.54.1**

Not present.

**0.56.0**

```json
{
  "anyOf": [
    {
      "items": {
        "exclusiveMaximum": 1000000000.0,
        "exclusiveMinimum": -1000000000.0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    {
      "properties": {
        "x": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "y": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        },
        "z": {
          "exclusiveMaximum": 1000000000.0,
          "exclusiveMinimum": -1000000000.0,
          "type": "number"
        }
      },
      "required": [
        "x",
        "y",
        "z"
      ],
      "type": "object"
    }
  ],
  "description": "A point in mm: [x, y, z] or {\"x\", \"y\", \"z\"}."
}
```

Native metadata comparison only; runtime compatibility is not verified.
