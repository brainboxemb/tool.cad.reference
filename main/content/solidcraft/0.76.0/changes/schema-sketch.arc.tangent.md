{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.76.0",
  "title": "sketch.arc.tangent — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.76.0/changes/schema-sketch.arc.tangent.html"
}

**Changed** · 0.75.0 → 0.76.0

[Back to version changes](../changes.md)

Previous command: 0.75.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.arc.tangent.md)

## Input: modified

| Field or JSON Pointer | 0.75.0 | 0.76.0 |
| --- | --- | --- |
| ` /$defs/ArcDirection ` | See value pair 1 | See value pair 1 |
| ` /description ` | `` "Draw an arc that leaves the end of a line, arc or spline tangent to it, and ends at `end`,\nheld by a tangent constraint." `` | `` "Draw an arc that leaves the end of a line, arc or spline tangent to it, and ends at `end`,\nheld by a tangent constraint; or, from a line, square to it, held by a perpendicular one." `` |
| ` /properties/curve/description ` | `` "The curve to be tangent to. Default: the first drawn curve that ends at `start`." `` | `` "The curve to be tangent (or square) to. Default: the first drawn curve that ends at `start`." `` |
| ` /properties/direction ` | See value pair 4 | See value pair 4 |

#### Value pair 1: ` /$defs/ArcDirection `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "description": "How `sketch.arc.tangent`'s arc leaves the curve it starts on.",
  "oneOf": [
    {
      "const": "tangent",
      "description": "Straight on, held by a tangent constraint.",
      "type": "string"
    },
    {
      "const": "left",
      "description": "Square to the line, a quarter turn to its left, held by a perpendicular constraint.",
      "type": "string"
    },
    {
      "const": "right",
      "description": "Square to the line, a quarter turn to its right, held by a perpendicular constraint.",
      "type": "string"
    }
  ]
}
```

#### Value pair 4: ` /properties/direction `

**0.75.0**

Not present.

**0.76.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/ArcDirection"
    },
    {
      "type": "null"
    }
  ],
  "default": null,
  "description": "How the arc leaves that curve, as the curve runs into `start`: `tangent`, straight on, or\n`left` or `right`, square to it (from a line only). Default: tangent."
}
```

Native metadata comparison only; runtime compatibility is not verified.
