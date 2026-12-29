{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.77.0",
  "title": "weld.size_up_to — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.77.0/changes/schema-weld.size_up_to.html"
}

**Changed** · 0.76.0 → 0.77.0

[Back to version changes](../changes.md)

Previous command: 0.76.0 (historical snapshot; not published as HTML).

[Current command](../commands/weld.size_up_to.md)

## Input: modified

| Field or JSON Pointer | 0.76.0 | 0.77.0 |
| --- | --- | --- |
| ` /$defs/WeldToMeasure/properties/both_sides/description ` | ` "both sides. Default: false." ` | ` "both sides. weld.create refuses it for a fillet, butt, edge, tack or surfacing weld with path,\nexcept a groove x, k, uu or jj with no other_side. Default: false." ` |
| ` /$defs/WeldToMeasure/properties/density/description ` | ` "Material density in kg/m³, as a number or unitless expression. Omitted: no mass." ` | ` "Material density in kg/m³, as a number or unitless expression. The bead itself adds no\nmass; the bodies weld.to_bodies makes of it have this density. Omitted: they are given no\nmaterial." ` |
| ` /$defs/WeldToMeasure/properties/other_side/description ` | See value pair 3 | See value pair 3 |

#### Value pair 3: ` /$defs/WeldToMeasure/properties/other_side/description `

**0.76.0**

```json
"With both_sides: the other side's own weld where it differs from the arrow side's (its\ntype, groove, penetration, face and sizes). Omitted: the same weld on both sides."
```

**0.77.0**

```json
"With both_sides: the other side's own weld where it differs from the arrow side's (its\ntype, groove, penetration, face and sizes). Omitted: the same weld on both sides.\nweld.create refuses it without both_sides, and for a weld with path."
```

Native metadata comparison only; runtime compatibility is not verified.
