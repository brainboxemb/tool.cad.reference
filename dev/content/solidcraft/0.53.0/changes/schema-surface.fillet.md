{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "surface.fillet — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/schema-surface.fillet.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/surface.fillet.md)

[Current command](../commands/surface.fillet.md)

## Input: modified

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` /$defs/FilletFace/description ` | ` "One of the two faces to round between: a surface body and a point on its (one) face." ` | ` "One of the two faces to round between: a surface body (of one face) or a solid body, and a\npoint on the face. At most one of the two may be a solid." ` |
| ` /$defs/FilletFace/properties/body/description ` | ` "The surface body, by name." ` | ` "The body, by name: a surface body of one face, or a solid body (the other of the two must\nthen be a surface body). A solid is never changed: the blend rolls on its picked face and\nis sewn to the surface, not joined to the solid." ` |
| ` /$defs/FilletFace/properties/point/description ` | See value pair 3 | See value pair 3 |
| ` /description ` | See value pair 4 | See value pair 4 |
| ` /properties/a/description ` | `` "One of the two faces. Its body keeps the result with `trim` both or first." `` | `` "One of the two faces. Its body keeps the result with `trim` both or first (when it is a\nsurface; with a solid here, the surface `b` keeps it)." `` |
| ` /properties/trim/description ` | See value pair 6 | See value pair 6 |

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
"Round the seam between two surface bodies: each is cut where the other meets it, keeping the\nside its point is on; the kept pieces are sewn into `a`'s body (`b`'s is then gone) and the\nseam is rounded with a fillet of `radius`. Each body is one face. The two surfaces must meet\nalong one seam (one edge once cut): surfaces that meet along more than one seam are refused.\nOne undo step."
```

**0.53.0**

```json
"Round the seam between two surface bodies, or between a surface body and a face of a solid\nbody: each is cut where the other meets it, keeping the side its point is on; the kept pieces\nare sewn into `a`'s body (`b`'s is then gone) and the seam is rounded with a fillet of\n`radius`. Each surface body is one face. With a solid (`a` or `b`, not both) the solid is left\nas it was: the round is built where the ball touches the surface and the solid's picked face,\nand only the surface is cut back and sewn to it (or, with `trim` none, the round alone is a\nnew surface body); the result is not joined to the solid. The two must meet along one seam\n(one edge once cut): more than one seam is refused. One undo step."
```

#### Value pair 6: ` /properties/trim/description `

**0.52.0**

```json
"What is left of the two surfaces. `both` (the default): each is cut back to the round and\nsewn to it, one body under `a`'s name (`b`'s body is gone). `first`: only `a` is cut back\nand sewn to the round; `b` is left as it was. `none`: neither changes, and the round alone\nis a new surface body."
```

**0.53.0**

```json
"What is left of the two surfaces. `both` (the default): each is cut back to the round and\nsewn to it, one body under `a`'s name (`b`'s body is gone). `first`: only `a` is cut back\nand sewn to the round; `b` is left as it was. `none`: neither changes, and the round alone\nis a new surface body. With a solid face, `both` and `first` alike cut back only the\nsurface and sew it to the round, under the surface's name (the solid is never cut)."
```

Native metadata comparison only; runtime compatibility is not verified.
