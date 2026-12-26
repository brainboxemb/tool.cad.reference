{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.constraint.horizontal — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.constraint.horizontal.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.constraint.horizontal.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |
| ` /properties/points/description ` | `` "Exactly two points: ids, or a line's middle as `{midpoint: line_id}`. When it is a list,\n`line` is ignored; anything else is ignored, as if the key were left out." `` | `` "Two to 200 distinct points: ids, or a line's middle as `{midpoint: line_id}`. When it is a list,\n`line` is ignored; anything else is ignored, as if the key were left out." `` |
| ` /properties/points/maxItems ` | ` 2 ` | ` 200 ` |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Make a line horizontal (`sketch.constraint.horizontal`) or vertical\n(`sketch.constraint.vertical`), or two points level (same height) or plumb (one above the\nother), by `line` or by `points`: as `sketch.constraint.horizontal_vertical`, with the\ndirection set by the command instead of by `mode`."
```

**0.73.0**

```json
"Make a line horizontal (`sketch.constraint.horizontal`) or vertical\n(`sketch.constraint.vertical`), or points level (same height) or plumb (one above the\nother), by `line` or by `points`: as `sketch.constraint.horizontal_vertical`, with the\ndirection set by the command instead of by `mode`."
```

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | `` "What `sketch.constraint.horizontal_vertical`, `horizontal`, `vertical`, `parallel`, `perpendicular`, `collinear`,\n`concentric` and `midpoint` return." `` | ` "What Horizontal/Vertical, Horizontal and Vertical return. A list of more than two\npoints adds one constraint from the first point to each other point in one undo step." ` |
| ` /properties/constraints ` | **Not present** | ` {"description": "Every alignment constraint added, in selection order. Absent for a line or two points.", "items": {"type": "string"}, "type": "array"} ` |
| ` /title ` | ` "ConstraintResult" ` | ` "AxisAlignResult" ` |

Native metadata comparison only; runtime compatibility is not verified.
