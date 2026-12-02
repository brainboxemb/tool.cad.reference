{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "drawing.view.inspect — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-drawing.view.inspect.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/drawing.view.inspect.md)

[Current command](../commands/drawing.view.inspect.md)

## Output: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/Axonometry ` | See value pair 1 | See value pair 1 |
| ` /properties/axonometry ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/Axonometry"}, {"type": "null"}], "description": "A pictorial view's axonometry."} ` |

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
        "finished_sketch": {
          "description": "Name of the sketch finished before this edit started.",
          "type": "string"
        },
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

Native metadata comparison only; runtime compatibility is not verified.
