{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.50.0",
  "title": "sketch.dimension — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.50.0/changes/schema-sketch.dimension.html"
}

**Changed** · 0.49.0 → 0.50.0

[Back to version changes](../changes.md)

[Previous command](../../0.49.0/commands/sketch.dimension.md)

[Current command](../commands/sketch.dimension.md)

## Input: modified

| Field or JSON Pointer | 0.49.0 | 0.50.0 |
| --- | --- | --- |
| ` /$defs/DimensionEntities/anyOf ` | See value pair 1 | See value pair 1 |
| ` /$defs/DimensionEntities/description ` | See value pair 2 | See value pair 2 |

#### Value pair 1: ` /$defs/DimensionEntities/anyOf `

**0.49.0**

```json
[
  {
    "type": "string"
  },
  {
    "items": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "properties": {
            "body": {
              "description": "The body's name. Default: any body. Text only; anything else is read as left out.",
              "type": "string"
            },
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
            "body": {
              "description": "The body's name. Default: any body. Text only; anything else is read as left out.",
              "type": "string"
            },
            "vertex": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "vertex"
          ],
          "type": "object"
        }
      ]
    },
    "maxItems": 2,
    "minItems": 1,
    "type": "array"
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
    "items": {
      "anyOf": [
        {
          "type": "string"
        },
        {
          "properties": {
            "body": {
              "description": "The body's name. Default: any body. Text only; anything else is read as left out.",
              "type": "string"
            },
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
            "body": {
              "description": "The body's name. Default: any body. Text only; anything else is read as left out.",
              "type": "string"
            },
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
          "properties": {
            "body": {
              "description": "The body's name. Default: any body. Text only; anything else is read as left out.",
              "type": "string"
            },
            "face": {
              "$ref": "#/$defs/Point3"
            }
          },
          "required": [
            "face"
          ],
          "type": "object"
        }
      ]
    },
    "maxItems": 2,
    "minItems": 1,
    "type": "array"
  }
]
```

#### Value pair 2: ` /$defs/DimensionEntities/description `

**0.49.0**

```json
"One or two entities: a curve or point id (`l1`, `p3`, `l1.start`, `c1.center`), `x` or `y` (a sketch axis), `mid:<line id>` (a line's midpoint), or a model edge `{edge: [x, y, z], body?}` or vertex `{vertex: [x, y, z], body?}`, projected into the sketch first and measured there. One id may be given as text instead of a list."
```

**0.50.0**

```json
"One or two entities: a curve or point id (`l1`, `p3`, `l1.start`, `c1.center`), `x` or `y` (a sketch axis), `mid:<line id>` (a line's midpoint), or a model edge `{edge: [x, y, z], body?}` or vertex `{vertex: [x, y, z], body?}`, projected into the sketch first and measured there. In a 3D sketch, a 3D point or line and a plane: `xy`, `yz`, `xz`, a construction plane's name, or a planar model face `{face: [x, y, z], body?}`. One id may be given as text instead of a list."
```

Native metadata comparison only; runtime compatibility is not verified.
