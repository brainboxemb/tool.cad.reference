{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "sketch.drawing_bounds — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-sketch.drawing_bounds.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/sketch.drawing_bounds.md)

## Output: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /properties/edges/description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /properties/edges/description `

**0.61.0**

```json
"How many drawn entities the file has (lines, arcs, circles, ellipses, splines, conics and\ntexts): about what the insert adds curves for, so a window can tell whether the sketch\ntakes the drawing as drawn."
```

**0.73.0**

```json
"How many drawn entities the file has (lines, arcs, circles, ellipses, splines, conics and\ntexts): about what the insert adds curves for, so a window can tell whether the sketch\ntakes the drawing as drawn. This includes text and points, which do not become curves,\nand short edges that insertion may collapse when it welds endpoints. Placement, scale\nand the insertion tolerance can therefore change the number of curves actually added."
```

Native metadata comparison only; runtime compatibility is not verified.
