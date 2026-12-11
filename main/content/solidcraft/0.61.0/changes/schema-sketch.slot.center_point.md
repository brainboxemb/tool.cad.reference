{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "sketch.slot.center_point — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/schema-sketch.slot.center_point.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.slot.center_point.md)

## Input: modified

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` /$defs/CornerPoint ` | See value pair 1 | See value pair 1 |
| ` /properties/center/$ref ` | ` "#/$defs/Point2" ` | ` "#/$defs/CornerPoint" ` |
| ` /properties/center/description ` | ` "The slot's centre, [x, y] in mm." ` | ` "The slot's centre, [x, y] in mm. A coordinate typed as an expression over the design's\nparameters fixes the centre where they put it, so the slot follows them." ` |
| ` /properties/end/$ref ` | ` "#/$defs/Point2" ` | ` "#/$defs/CornerPoint" ` |
| ` /properties/end/description ` | `` "The centre of one end arc, [x, y] in mm; the other end is its mirror image through `center`." `` | `` "The centre of one end arc, [x, y] in mm, given as `center` is; the other end is its mirror\nimage through `center`." `` |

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
