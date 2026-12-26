{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "form.prototype.insert_loop — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-form.prototype.insert_loop.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/form.prototype.insert_loop.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"Use edge: [a,b] and fraction?: interior 0..1 (0.5), or face: active hierarchical leaf and axis: U=0/V=1 for its midpoint. tolerance?: hierarchical CAD fit tolerance in mm. Insert an edge ring or open strip. Compatible mirrored strips retain source details. Mixed-depth cuts follow exact aligned stations and existing fine seams; arbitrary mixed-depth fractions and conflicting mirror cuts remain unsupported."
```

**0.73.0**

```json
"Use edge: [a,b] and fraction?: interior 0..1 (0.5), or face: active hierarchical leaf and axis: U=0/V=1 for its midpoint. tolerance?: hierarchical CAD fit tolerance in mm. Insert an edge ring or open strip. fraction starts at edge[0] on a refined Form and at the lower vertex ID on an unrefined one. With mirror symmetry the mirrored loop is inserted too. Compatible mirrored strips retain source details. Faces refined to different depths take a cut only at exact aligned stations and existing fine seams: refine all faces along the loop equally for any other fraction. On a refined Form an edge that crosses the mirror plane takes only 0.5, and a loop whose mirrored loop cuts the same face in the other direction is refused."
```

Native metadata comparison only; runtime compatibility is not verified.
