{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.polygon.inscribed — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.polygon.inscribed.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.polygon.inscribed.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/CornerPoint ` | See value pair 1 | See value pair 1 |
| ` /$defs/LengthExpr ` | See value pair 2 | See value pair 2 |
| ` /properties/center/$ref ` | ` "#/$defs/Point2" ` | ` "#/$defs/CornerPoint" ` |
| ` /properties/center/description ` | ` "The centre, as [x, y] or {x, y} in mm. An expression, a point's id or a snap is not taken." ` | ` "The centre, as [x, y] or {x, y} in mm. A coordinate typed as an expression over the\ndesign's parameters fixes the centre where they put it, so the polygon follows them. A\npoint's id or a snap is not taken." ` |

#### Value pair 1: ` /$defs/CornerPoint `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "$ref": "#/$defs/Point2"
    },
    {
      "items": {
        "$ref": "#/$defs/LengthExpr"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    }
  ],
  "description": "A corner: [x, y] or {x, y} in mm, or [x, y] where a coordinate is an expression over the design's parameters and the sketch's other points (\"p1.x\"), such as [\"w / 2\", 5]: the corner is then fixed and follows the parameters; text naming no parameter, such as \"5\", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the corner. Not a point's id or a snap."
}
```

#### Value pair 2: ` /$defs/LengthExpr `

**0.57.0**

Not present.

**0.61.0**

```json
{
  "anyOf": [
    {
      "exclusiveMaximum": 1000000000.0,
      "exclusiveMinimum": -1000000000.0,
      "type": "number"
    },
    {
      "maxLength": 4096,
      "minLength": 1,
      "pattern": "[^\\u0009-\\u000d\\u0020\\u0085\\u00a0\\u1680\\u2000-\\u200a\\u2028-\\u2029\\u202f\\u205f\\u3000]",
      "type": "string"
    }
  ],
  "description": "A length: a number in the design's length unit, or an expression such as \"w / 2\" or \"30 mm\"."
}
```

Native metadata comparison only; runtime compatibility is not verified.
