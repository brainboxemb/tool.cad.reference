{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.slot.overall — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.slot.overall.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.slot.overall.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/CornerPoint ` | See value pair 1 | See value pair 1 |
| ` /properties/p0/$ref ` | ` "#/$defs/Point2" ` | ` "#/$defs/CornerPoint" ` |
| ` /properties/p0/description ` | See value pair 3 | See value pair 3 |
| ` /properties/p1/$ref ` | ` "#/$defs/Point2" ` | ` "#/$defs/CornerPoint" ` |
| ` /properties/p1/description ` | `` "The outer end of the other round end. The distance from `p0` must be more than `width`." `` | `` "The outer end of the other round end, given as `p0` is. The distance from `p0` must be\nmore than `width`." `` |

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

#### Value pair 3: ` /properties/p0/description `

**0.57.0**

```json
"The outer end of one round end, on the slot's axis, as [x, y] or {x, y} in mm. An\nexpression, a point's id or a snap is not taken."
```

**0.61.0**

```json
"The outer end of one round end, on the slot's axis, as [x, y] or {x, y} in mm. A\ncoordinate typed as an expression over the design's parameters adds a point there, on the\nround end and the slot's centre line, fixed where the parameters put it, so the slot\nfollows them. A point's id or a snap is not taken."
```

Native metadata comparison only; runtime compatibility is not verified.
