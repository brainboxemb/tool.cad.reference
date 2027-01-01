{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "form.prototype.insert_points — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-form.prototype.insert_points.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.insert_points.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"points: [{edge:[a,b],fraction:0..1}], ordered chain on opposite logical face sides. Fractions start at the lower vertex ID on exact fitted CAD source curves, not arc length. tolerance?: active/saved Finish tolerance (0.01 mm). With mirror symmetry the mirrored chain is inserted too; where both chains cut one edge the point goes midway between the two positions, on an edge across the mirror plane to its middle. One undoable topology edit."
```

**0.79.0**

```json
"points: [{edge:[a,b],fraction:0..1}], ordered chain of edges, each on one logical face with the edge before it. Between opposite sides the chain splits the face in two by local refinement. A chain that also turns corners, to the edge beside, splits the cage of an unrefined Form instead: a corner makes three faces with a new point inside, the surface moves slightly, and the chain has to run from open border to open border or close into a loop. Fractions start at the lower vertex ID on exact fitted CAD source curves, not arc length; for a chain with a corner they are shares of the cage edges. tolerance?: active/saved Finish tolerance (0.01 mm). With mirror symmetry the mirrored chain is inserted too; where both chains cut one edge the point goes midway between the two positions, on an edge across the mirror plane to its middle. One undoable topology edit."
```

Native metadata comparison only; runtime compatibility is not verified.
