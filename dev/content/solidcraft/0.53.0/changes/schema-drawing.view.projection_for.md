{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "drawing.view.projection_for — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-drawing.view.projection_for.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/drawing.view.projection_for.md)

[Current command](../commands/drawing.view.projection_for.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/Axonometry ` | See value pair 1 | See value pair 1 |
| ` /description ` | `` "What `drawing.view.projection_for` takes: the parent, and a point by its offset from the\nparent's centre." `` | `` "What `drawing.view.projection_for` takes: the parent, a point by its offset from the parent's\ncentre, and the axonometry of a pictorial view there." `` |
| ` /properties/axonometry ` | **Not present** | ` {"$ref": "#/$defs/Axonometry", "description": "The axonometry of the pictorial view a diagonal gives (isometric when not given); a side's\nview has none."} ` |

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

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /properties/kind/description ` | `` "`orthographic` (a projected view, lined up), `pictorial` (an isometric view, placed apart) or\n`none`." `` | `` "`orthographic` (a projected view, lined up), `pictorial` (a pictorial view, placed apart) or\n`none`." `` |

Native metadata comparison only; runtime compatibility is not verified.
