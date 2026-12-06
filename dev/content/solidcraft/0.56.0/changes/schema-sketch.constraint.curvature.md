{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "sketch.constraint.curvature — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/schema-sketch.constraint.curvature.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/sketch.constraint.curvature.md)

[Current command](../commands/sketch.constraint.curvature.md)

## Input: modified

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` /$defs/CurveId/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/CurveId/description ` | `` "A curve's id in the sketch, such as `c3`." `` | `` "A curve's id in the sketch, such as `c3`, or a model edge or another sketch's curve projected into the sketch first." `` |
| ` /$defs/CurveId/type ` | ` "string" ` | **Not present** |
| ` /$defs/Point3 ` | See value pair 4 | See value pair 4 |
| ` /$defs/SketchKey ` | **Not present** | ` {"anyOf": [{"minimum": 0, "type": "integer"}, {"type": "string"}], "description": "A sketch's feature id (a whole number, 0 or more) or its name."} ` |

#### Value pair 1: ` /$defs/CurveId/anyOf `

**0.54.1**

Not present.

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
          "edge"
        ]
      },
      {
        "required": [
          "vertex"
        ]
      },
      {
        "required": [
          "sketch",
          "curve"
        ]
      },
      {
        "required": [
          "sketch",
          "point"
        ]
      },
      {
        "required": [
          "axis"
        ]
      }
    ],
    "properties": {
      "axis": {
        "enum": [
          "X",
          "Y",
          "Z"
        ],
        "type": "string"
      },
      "body": {
        "type": "string"
      },
      "curve": {
        "type": "string"
      },
      "edge": {
        "$ref": "#/$defs/Point3"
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
  }
]
```

#### Value pair 4: ` /$defs/Point3 `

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
