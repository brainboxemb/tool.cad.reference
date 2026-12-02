{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "drawing.view.projected — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-drawing.view.projected.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/drawing.view.projected.md)

[Current command](../commands/drawing.view.projected.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/Axonometry ` | See value pair 1 | See value pair 1 |
| ` /$defs/ProjectedSide/description ` | See value pair 2 | See value pair 2 |
| ` /properties/axonometry ` | **Not present** | ` {"$ref": "#/$defs/Axonometry", "description": "A pictorial view's axonometry (isometric when not given); refused with a side."} ` |

#### Value pair 1: ` /$defs/Axonometry `

**0.52.0**

Not present.

**0.53.0**

```json
{
  "description": "A pictorial view's axonometry: isometric (the default: its parent's paper x, paper y and depth at one scale), dimetric (ISO 5456-3's: the depth at half, for a view of main importance), or {scales: [x, y, depth]}, any three scales in proportion (a trimetric view's; each squared at most the other two squared together).",
  "oneOf": [
    {
      "enum": [
        "isometric",
        "dimetric"
      ],
      "type": "string"
    },
    {
      "additionalProperties": false,
      "properties": {
        "scales": {
          "items": {
            "exclusiveMinimum": 0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "required": [
        "scales"
      ],
      "type": "object"
    }
  ]
}
```

#### Value pair 2: ` /$defs/ProjectedSide/description `

**0.52.0**

```json
"Where it sits by its parent: left, right, above or below for a projected view (the drawing's projection says which side of the model it shows), or above_right, above_left, below_right or below_left for an isometric (pictorial) view on that diagonal."
```

**0.53.0**

```json
"Where it sits by its parent: left, right, above or below for a projected view (the drawing's projection says which side of the model it shows), or above_right, above_left, below_right or below_left for a pictorial view on that diagonal (isometric unless an axonometry is given)."
```

Native metadata comparison only; runtime compatibility is not verified.
