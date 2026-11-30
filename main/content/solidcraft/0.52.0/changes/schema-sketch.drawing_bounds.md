{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "sketch.drawing_bounds — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-sketch.drawing_bounds.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/sketch.drawing_bounds.md)

[Current command](../commands/sketch.drawing_bounds.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/dpi ` | **Not present** | `` {"description": "The dots per inch an SVG's pixels are read at, 1 to 10000, as `sketch.insert_svg`'s\n`dpi`. Default: 96. For SVG drawings; a DXF has no pixels.", "format": "double", "type": ["number", "null"]} `` |
| ` /properties/fit ` | **Not present** | `` {"description": "Whether to also work out the smallest Simplify distance at which the insert fits a\nsketch, as `auto_simplify`. Default: false.", "type": ["boolean", "null"]} `` |

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /properties/auto_simplify ` | See value pair 1 | See value pair 1 |
| ` /properties/edges ` | See value pair 2 | See value pair 2 |
| ` /required ` | ` ["min", "max", "width", "height"] ` | ` ["min", "max", "width", "height", "edges"] ` |

#### Value pair 1: ` /properties/auto_simplify `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "With `fit`: the smallest Simplify distance, mm on the drawing to 0.01, at which the insert\nadds it to a sketch without running out of points or curves: 0 when it fits as drawn.\nLeft out when no distance up to the cap (a hundredth of the drawing's span, and 100 mm)\ndoes, and when `fit` is not given.",
  "format": "double",
  "type": [
    "number",
    "null"
  ]
}
```

#### Value pair 2: ` /properties/edges `

**0.50.0**

Not present.

**0.52.0**

```json
{
  "description": "How many drawn entities the file has (lines, arcs, circles, ellipses, splines, conics and\ntexts): about what the insert adds curves for, so a window can tell whether the sketch\ntakes the drawing as drawn.",
  "format": "uint",
  "minimum": 0,
  "type": "integer"
}
```

Native metadata comparison only; runtime compatibility is not verified.
