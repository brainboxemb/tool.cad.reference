{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "surface.chamfer — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-surface.chamfer.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/surface.chamfer.md)

[Current command](../commands/surface.chamfer.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/FilletFace/description ` | ` "One of the two faces to round between: a surface body and a point on its (one) face." ` | ` "One of the two faces to round between: a surface body (of one face) or a solid body, and a\npoint on the face. At most one of the two may be a solid." ` |
| ` /$defs/FilletFace/properties/body/description ` | ` "The surface body, by name." ` | ` "The body, by name: a surface body of one face, or a solid body (the other of the two must\nthen be a surface body). A solid is never changed: the blend rolls on its picked face and\nis sewn to the surface, not joined to the solid." ` |
| ` /$defs/FilletFace/properties/point/description ` | See value pair 3 | See value pair 3 |
| ` /description ` | See value pair 4 | See value pair 4 |
| ` /properties/trim/description ` | `` "What is left of the two surfaces, as for `surface.fillet`. Default: both. `first` always\nmeans `a`, whichever surface is the reference." `` | `` "What is left of the two surfaces, as for `surface.fillet`. Default: both. `first` always\nmeans `a`, whichever surface is the reference. With a solid face, `both` and `first` alike\ncut back only the surface (the solid is never cut)." `` |

#### Value pair 3: ` /$defs/FilletFace/properties/point/description `

**0.52.0**

```json
"A point [x, y, z] in mm on the face. It also picks the side of the other surface that is\nkept: the side the rolling ball (or the bevel) stays on. Pick it farther from the seam than\nthe round or bevel reaches: a point the round or bevel would cut away is refused."
```

**0.53.0**

```json
"A point [x, y, z] in mm on the face; on a solid it picks which of its faces the blend rolls\non. It also picks the side of the other surface or face that is kept: the side the rolling\nball (or the bevel) stays on. Pick it farther from the seam than the round or bevel\nreaches: a point the round or bevel would cut away is refused."
```

#### Value pair 4: ` /description `

**0.52.0**

```json
"Bevel the seam between two surface bodies (`surface.chamfer`, #769): each is cut where the\nother meets it, keeping the side its point is on; the kept pieces are sewn into `a`'s body\n(`b`'s is then gone, with `trim` both) and the seam is bevelled `distance` back along each\nsurface, or `distance` along the reference surface and `distance2` along the other, or\n`distance` along the reference surface at `angle` to it. The reference surface is not `a` by\ndefault: it is whichever of the two faces has its normal, at the middle of the seam on the\nsewn body, pointing most upward (+Z); `flip` takes the one pointing most downward (-Z)\ninstead. Each body is one face. The two surfaces must meet along one seam (one edge once\ncut): surfaces that meet along more than one seam are refused. One undo step."
```

**0.53.0**

```json
"Bevel the seam between two surface bodies, or between a surface body and a face of a solid\nbody (`surface.chamfer`, #769): each is cut where the other meets it, keeping the side its\npoint is on; the kept pieces are sewn into `a`'s body (`b`'s is then gone, with `trim` both)\nand the seam is bevelled `distance` back along each surface, or `distance` along the\nreference surface and `distance2` along the other, or `distance` along the reference surface\nat `angle` to it. The reference surface is not `a` by default: it is whichever of the two\nfaces has its normal, at the middle of the seam on the sewn body, pointing most upward (+Z);\n`flip` takes the one pointing most downward (-Z) instead. Each surface body is one face. With\na solid (`a` or `b`, not both) the solid is left as it was, as for `surface.fillet`: only the\nsurface is cut back and sewn to the bevel (or the bevel alone, with `trim` none). The two must\nmeet along one seam (one edge once cut): more than one seam is refused. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
