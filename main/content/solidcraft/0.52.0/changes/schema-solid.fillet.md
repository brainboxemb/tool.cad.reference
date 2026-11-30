{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "solid.fillet — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-solid.fillet.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/solid.fillet.md)

[Current command](../commands/solid.fillet.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs/FilletFitParam/description ` | See value pair 1 | See value pair 1 |
| ` /$defs/FilletFitParam/enum ` | ` ["exact", "reduce", "taper"] ` | ` ["exact", "reduce", "taper", "keep_edge"] ` |

#### Value pair 1: ` /$defs/FilletFitParam/description `

**0.50.0**

```json
"What a radius too large for the geometry around the edges does: exact (the default) refuses it naming the largest that fits, reduce reduces it where it doesn't fit, taper follows the room along straight edges between planar faces. reduce and taper take type: constant. Matching ignores case."
```

**0.52.0**

```json
"What a radius too large for the geometry around the edges does: exact (the default) refuses it naming the largest that fits, reduce reduces it where it doesn't fit, taper follows the room along straight edges between planar faces, keep_edge rounds a concave edge whose wall is lower than the radius with a round tangent to the floor only that ends on the wall's top edge (the top face and its edge stay as they are; the wall must be flat with a straight top edge parallel to the edge, its ends square to the edge or upright faces bounding the floor; other edges are rounded as usual). reduce, taper and keep_edge take type: constant. Matching ignores case."
```

Native metadata comparison only; runtime compatibility is not verified.
