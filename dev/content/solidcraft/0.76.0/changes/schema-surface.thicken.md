{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "surface.thicken — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-surface.thicken.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.thicken.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/Point3 ` | See value pair 1 | See value pair 1 |
| ` /properties/thickness/$ref ` | ` "#/$defs/LengthExpr" ` | **Not present** |
| ` /properties/thickness/anyOf ` | See value pair 3 | See value pair 3 |
| ` /properties/thickness/description ` | ` "How thick, along each surface's normal; negative: against it." ` | ` "How thick, along each surface's normal; negative: against it. One length, or one that varies across the sheet." ` |

#### Value pair 1: ` /$defs/Point3 `

**0.75.0**

Not present.

**0.76.0**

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

#### Value pair 3: ` /properties/thickness/anyOf `

**0.75.0**

Not present.

**0.76.0**

```json
[
  {
    "$ref": "#/$defs/LengthExpr"
  },
  {
    "additionalProperties": false,
    "description": "A thickness that varies across the sheet: a size at each of two different places (world coordinates, in mm), changing evenly along the line through them and on at that rate past them. The places are put on the first sheet and stay on that sheet: they move with it when its part moves, and not with another sheet's part. Giving `bodies` another first sheet puts them on that one, where they are shown. The thickness must stay on one side of zero over the whole sheet. Flat sheets only for now.",
    "properties": {
      "frame": {
        "default": "world",
        "description": "What the places are in: `world`, where the sheet is shown, or `component`, where it is modelled, as `timeline.inspect` has a saved feature's.",
        "enum": [
          "world",
          "component",
          null
        ]
      },
      "sizes": {
        "items": {
          "additionalProperties": false,
          "properties": {
            "at": {
              "$ref": "#/$defs/Point3"
            },
            "size": {
              "$ref": "#/$defs/LengthExpr"
            }
          },
          "required": [
            "at",
            "size"
          ],
          "type": "object"
        },
        "maxItems": 2,
        "minItems": 2,
        "type": "array"
      }
    },
    "required": [
      "sizes"
    ],
    "type": "object"
  }
]
```

Native metadata comparison only; runtime compatibility is not verified.
