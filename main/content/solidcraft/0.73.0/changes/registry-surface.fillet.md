{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.fillet — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.fillet.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.fillet.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Edit", "in_menu": true, "label": "Surface Fillet", "tab": "Surface"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"a, b: {body, point} (two bodies, a point [x,y,z] mm on each face: each a surface body of one face, or one of them a solid body, whose face at the point the ball rolls on; not both solids; the points pick the side of the other surface or face that is kept: the side the rolling ball stays on; a point the round would cut away is refused); radius: expr (length > 0); trim?: both|first|none (default both: each surface is cut back to the round and sewn to it, one body under a's name, b's body gone; first: only a is cut back and sewn to the round, b is left as it was; none: neither changes and the round alone is a new surface body; with a solid, both and first alike cut back only the surface and sew it to the round under the surface's name); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). The two must meet along one seam: more than one seam is refused. Each is cut where the other meets it, the kept pieces are sewn and the seam is rounded with an exact fillet. A solid is never changed: the round is not joined to it. One undo step; nothing is made if they don't meet, or the ball does not fit"
```

**0.73.0**

```json
"a, b: {body, point} (two bodies, a point [x,y,z] mm on each face: each a surface body of any number of faces (the seam runs across them, one round face per stretch of it between one face of each; a surface's own edges are not rounded, and where the seam turns at a sharp edge of one surface the rounds meet in a mitre that carries that edge on), or one of them a solid body, whose face at the point the ball rolls on; not both solids; the points pick the side of the other surface or face that is kept: the side the rolling ball stays on; a point the round would cut away is refused); radius: expr (length > 0); type?: constant|chord|curvature (default constant, a circular arc of the radius; chord: a circular arc whose chord, the width across the round, is `radius`; curvature or g2: curvature-continuous with both surfaces, meeting them where a circular round of the radius would); trim?: both|first|none (default both: each surface is cut back to the round and sewn to it, one body under a's name, b's body gone; first: only a is cut back and sewn to the round, b is left as it was; none: neither changes and the round alone is a new surface body; with a solid, both and first alike cut back only the surface and sew it to the round under the surface's name); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). Where they meet along more than one seam, every seam gets its own round under the same trim (none: one new body per seam, named in the order of the rounds' face names (each round's first by name), which follow the design's history, not the seams' order: tell the bodies apart by where they lie, not by their names' order; rounds that run into each other, as a closed seam's halves or a seam's rounds across several faces, are one body); if one does not fit, nothing is made and the refusal names that seam by a point on it. Each surface must be kept in one piece (a surface cut into several pieces is refused with first or none, and with a solid under any trim); a surface that ends inside the other without cutting it through is refused. Each is cut where the other meets it, the kept pieces are sewn and the seam is rounded with an exact fillet. A solid is never changed: the round is not joined to it. One undo step; nothing is made if they don't meet, or the ball does not fit; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
