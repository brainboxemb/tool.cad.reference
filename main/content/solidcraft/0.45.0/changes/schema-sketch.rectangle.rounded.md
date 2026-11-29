{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.45.0",
  "title": "sketch.rectangle.rounded — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.45.0/changes/schema-sketch.rectangle.rounded.html"
}

**Changed** · 0.43.0 → 0.45.0

[Back to version changes](../changes.md)

[Previous command](../../0.43.0/commands/sketch.rectangle.rounded.md)

[Current command](../commands/sketch.rectangle.rounded.md)

## Input: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /$defs/CornerPoint/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /$defs/CornerPoint/description `

**0.43.0**

```json
"A corner: [x, y] or {x, y} in mm, or [x, y] where a coordinate is an expression over the design's parameters, such as [\"w / 2\", 5]: the corner is then fixed and follows the parameters; text naming no parameter, such as \"5\", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the corner. Not a point's id or a snap."
```

**0.45.0**

```json
"A corner: [x, y] or {x, y} in mm, or [x, y] where a coordinate is an expression over the design's parameters and the sketch's other points (\"p1.x\"), such as [\"w / 2\", 5]: the corner is then fixed and follows the parameters; text naming no parameter, such as \"5\", is just that number, in the design's length unit (a JSON number is mm), and does not itself fix the corner. Not a point's id or a snap."
```

## Output: modified

| Field or JSON Pointer | 0.43.0 | 0.45.0 |
| --- | --- | --- |
| ` /properties/expression ` | **Not present** | ` {"description": "A sheet sketch keeps its radius expression without making a model parameter.", "type": ["string", "null"]} ` |
| ` /properties/param/type ` | ` "string" ` | ` ["string", "null"] ` |

Native metadata comparison only; runtime compatibility is not verified.
