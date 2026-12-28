{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "form.prototype.weld — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-form.prototype.weld.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.weld.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"other: {kind:draft,part} or {kind:feature,feature}; first_edge,second_edge. Identify equal free openings, opposite winding, midpoint controls, maximum sharpness. Symmetry stays on when the joined cage has it; otherwise it goes off and the reply has symmetry_off: true. The second object is consumed only on Finish; Cancel and undo restore it."
```

**0.75.0**

```json
"other: {kind:draft,part} or {kind:feature,feature}; first_edge?, second_edge?: one free edge of each of two equal openings; within?: mm, instead of the edges. Openings: identify equal free openings, opposite winding, midpoint controls, maximum sharpness. Within: every rim point of the other Form at most that far from a rim point of this Form joins it, chains of such points as one, at their centroid; refused when nothing is that close, when two points of one face would join or one would land where another point of one of its faces lies, or when the result is not a valid cage. The reply's weld: {points, into} tells what joined. Symmetry stays on when the joined cage has it; otherwise it goes off and the reply has symmetry_off: true. The second object is consumed only on Finish; Cancel and undo restore it."
```

Native metadata comparison only; runtime compatibility is not verified.
