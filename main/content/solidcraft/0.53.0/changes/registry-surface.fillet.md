{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.53.0",
  "title": "surface.fillet — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.53.0/changes/registry-surface.fillet.html"
}

**Changed** · 0.52.0 → 0.53.0

[Back to version changes](../changes.md)

[Previous command](../../0.52.0/commands/surface.fillet.md)

[Current command](../commands/surface.fillet.md)

## Registry fields

| Field or JSON Pointer | 0.52.0 | 0.53.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.52.0**

```json
"a, b: {body, point} (two surface bodies of one face each, a point [x,y,z] mm on each face; the points pick the side of the other surface that is kept: the side the rolling ball stays on; a point the round would cut away is refused); radius: expr (length > 0); trim?: both|first|none (default both: each surface is cut back to the round and sewn to it, one body under a's name, b's body gone; first: only a is cut back and sewn to the round, b is left as it was; none: neither changes and the round alone is a new surface body); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). The two surfaces must meet along one seam: more than one seam is refused. Each surface is cut where the other meets it, the kept pieces are sewn into a's body and the seam is rounded with an exact fillet. One undo step; nothing is made if the surfaces don't meet, or the ball does not fit"
```

**0.53.0**

```json
"a, b: {body, point} (two bodies, a point [x,y,z] mm on each face: each a surface body of one face, or one of them a solid body, whose face at the point the ball rolls on; not both solids; the points pick the side of the other surface or face that is kept: the side the rolling ball stays on; a point the round would cut away is refused); radius: expr (length > 0); trim?: both|first|none (default both: each surface is cut back to the round and sewn to it, one body under a's name, b's body gone; first: only a is cut back and sewn to the round, b is left as it was; none: neither changes and the round alone is a new surface body; with a solid, both and first alike cut back only the surface and sew it to the round under the surface's name); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). The two must meet along one seam: more than one seam is refused. Each is cut where the other meets it, the kept pieces are sewn and the seam is rounded with an exact fillet. A solid is never changed: the round is not joined to it. One undo step; nothing is made if they don't meet, or the ball does not fit"
```

Native metadata comparison only; runtime compatibility is not verified.
