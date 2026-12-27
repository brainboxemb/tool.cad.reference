{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "form.prototype.insert_points — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/registry-form.prototype.insert_points.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.insert_points.md)

## Registry fields

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.73.0**

```json
"points: [{edge:[a,b],fraction:0..1}], ordered chain on opposite logical face sides. Fractions start at the lower vertex ID on exact fitted CAD source curves, not arc length. tolerance?: active/saved Finish tolerance (0.01 mm). One undoable topology edit."
```

**0.74.0**

```json
"points: [{edge:[a,b],fraction:0..1}], ordered chain on opposite logical face sides. Fractions start at the lower vertex ID on exact fitted CAD source curves, not arc length. tolerance?: active/saved Finish tolerance (0.01 mm). With mirror symmetry the mirrored chain is inserted too; where both chains cut one edge the point goes midway between the two positions, on an edge across the mirror plane to its middle. One undoable topology edit."
```

Native metadata comparison only; runtime compatibility is not verified.
