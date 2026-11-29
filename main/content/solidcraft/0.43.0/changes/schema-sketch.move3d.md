{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.43.0",
  "title": "sketch.move3d — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.43.0/changes/schema-sketch.move3d.html"
}

**Changed** · 0.42.0 → 0.43.0

[Back to version changes](../changes.md)

[Previous command](../../0.42.0/commands/sketch.move3d.md)

[Current command](../commands/sketch.move3d.md)

## Input: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /allOf ` | **Not present** | ` [{"anyOf": [{"required": ["wire"]}, {"required": ["point"]}]}, {"not": {"required": ["wire", "point"]}}, {"not": {"required": ["point", "index"]}}, {"anyOf": [{"required": ["to"]}, {"required": ["by"]}]}] ` |
| ` /anyOf ` | ` [{"required": ["to"]}, {"required": ["by"]}] ` | **Not present** |
| ` /description ` | ` "Move one fit point of a drawn 3D curve or point, to a world point or by a world offset. The\npoints joined to it move too. One undo step." ` | ` "Move one fit point of a drawn 3D curve or point, or a point on the sketch plane, to a world\npoint or by a world offset. The points joined to it move too. One undo step." ` |
| ` /properties/point ` | See value pair 4 | See value pair 4 |
| ` /required ` | ` ["wire"] ` | **Not present** |

#### Value pair 4: ` /properties/point `

**0.42.0**

Not present.

**0.43.0**

```json
{
  "description": "Instead of `wire`: a point on the sketch plane (`l1.end`, `p3`: a line's end, a fit point\nof a spline, a lone point). The lines and fit-point splines through it, or the lone\npoint, become drawn 3D curves through the same places first; their constraints and\ndimensions go. Needs 3D Sketch on.",
  "type": "string"
}
```

## Output: modified

| Field or JSON Pointer | 0.42.0 | 0.43.0 |
| --- | --- | --- |
| ` /properties/curves ` | **Not present** | `` {"description": "With `point`: the drawn 3D curves the plane geometry through it became.", "items": {"type": "string"}, "type": "array"} `` |
| ` /properties/index ` | **Not present** | `` {"description": "With `point`: which fit point of `wire` it is, for moving it again with `wire` and `index`.", "format": "uint", "minimum": 0, "type": ["integer", "null"]} `` |
| ` /properties/wire ` | **Not present** | `` {"description": "With `point`: the drawn curve the moved point is on now (the first of `curves`).", "type": ["string", "null"]} `` |

Native metadata comparison only; runtime compatibility is not verified.
