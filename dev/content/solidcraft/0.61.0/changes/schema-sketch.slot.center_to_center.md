{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.slot.center_to_center — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.slot.center_to_center.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

[Previous command](../../0.57.0/commands/sketch.slot.center_to_center.md)

[Current command](../commands/sketch.slot.center_to_center.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/CornerPoint ` | See value pair 1 | See value pair 1 |
| ` /properties/p0/$ref ` | ` "#/$defs/Point2" ` | ` "#/$defs/CornerPoint" ` |
| ` /properties/p0/description ` | ` "The centre of one round end, as [x, y] or {x, y} in mm. An expression, a point's id or a\nsnap is not taken." ` | ` "The centre of one round end, as [x, y] or {x, y} in mm. A coordinate typed as an\nexpression over the design's parameters fixes the centre where they put it, so it follows\nthem. A point's id or a snap is not taken." ` |
| ` /properties/p1/$ref ` | ` "#/$defs/Point2" ` | ` "#/$defs/CornerPoint" ` |
| ` /properties/p1/description ` | `` "The centre of the other round end. Not the same point as `p0`." `` | `` "The centre of the other round end, given as `p0` is. Not the same point as `p0`." `` |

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

Native metadata comparison only; runtime compatibility is not verified.
