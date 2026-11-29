{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "solid.bounding_solid — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-solid.bounding_solid.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/solid.bounding_solid.md)

[Current command](../commands/solid.bounding_solid.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/ComponentRef ` | **Not present** | ` {"description": "A component's id (a number) or its name.", "type": ["number", "string"]} ` |
| ` /properties/component ` | See value pair 2 | See value pair 2 |
| ` /properties/margins ` | See value pair 3 | See value pair 3 |

#### Value pair 2: ` /properties/component `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/ComponentRef"
    },
    {
      "type": "null"
    }
  ],
  "description": "Instead of `bodies`: an envelope of this component, a box around every body placed inside\nit (its subcomponents' at any depth, every placement), added to the component in its axes."
}
```

#### Value pair 3: ` /properties/margins `

**0.43.0**

Not present.

**0.45.0**

```json
{
  "description": "A margin for each side instead of `margin`, in this order: -X, +X, -Y, +Y, -Z, +Z. A\nnegative one sets that side into the bodies, but not past their opposite side.",
  "items": {
    "$ref": "#/$defs/LengthExpr"
  },
  "maxItems": 6,
  "minItems": 6,
  "type": [
    "array",
    "null"
  ]
}
```

Native metadata comparison only; runtime compatibility is not verified.
