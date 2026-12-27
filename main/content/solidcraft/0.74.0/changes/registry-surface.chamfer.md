{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.74.0",
  "title": "surface.chamfer — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.74.0/changes/registry-surface.chamfer.html"
}

**Changed** · 0.73.0 → 0.74.0

[Back to version changes](../changes.md)

Previous command: 0.73.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.chamfer.md)

## Registry fields

| Field or JSON Pointer | 0.73.0 | 0.74.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.73.0**

```json
"a, b: {body, point} (two bodies, in either order, a point [x,y,z] mm on each face: each a surface body of any number of faces, or one of them a solid body, whose face at the point the bevel runs on, as surface.fillet; not both solids; the points pick the side of the other surface or face that is kept; a point the bevel would cut away is refused); distance: expr (length > 0; alone: how far back along each surface the bevel reaches; with distance2 or angle: along the reference surface); distance2?: expr (length > 0: how far back along the other surface, not the reference) or angle?: expr (strictly between 0 and 180 deg: the angle the bevel makes with the reference surface), not both; flip?: bool (default false: the reference surface is the face whose normal at the middle of the seam points most upward, along the design's +Z when the chamfer is made (tilting its part afterwards, or editing it with both surfaces picked where they were, does not choose again), whichever of a and b it is, chosen at each seam on its own where there are several, so it may be a at one and b at another; a seam across several faces whose edges would not all choose the same surface is refused (distance alone builds it); a surface's normal points the way it was made or sewn; where both point upward alike in a tilted part, a is the reference, or the surface with a solid; true: the one pointing most downward, -Z, always the other of the two; no effect with distance alone); trim?: both|first|none (as surface.fillet: both: each surface is cut back and sewn to the bevel, one body under a's name; first: only a, whatever flip says; none: the bevel alone as a new surface body; with a solid, both and first alike cut back only the surface, and the solid is never changed); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). Where they meet along more than one seam, every seam gets its own bevel under the same trim (none: one new body per bevel, as surface.fillet); if one does not fit, nothing is made and the refusal names that seam by a point on it. Each surface must be kept in one piece, as surface.fillet. One undo step; nothing is made if they don't meet, or the bevel does not fit; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

**0.74.0**

```json
"a, b: {body, point} (two bodies, in either order, a point [x,y,z] mm on each face: each a surface body of any number of faces, or one of them a solid body, whose face at the point the bevel runs on, as surface.fillet; not both solids; the points pick the side of the other surface or face that is kept; a point the bevel would cut away is refused); distance: expr (length > 0; alone: how far back along each surface the bevel reaches; with distance2 or angle: along the reference surface); distance2?: expr (length > 0: how far back along the other surface, not the reference) or angle?: expr (strictly between 0 and 180 deg: the angle the bevel makes with the reference surface), not both; reference?: upward|first|second (which surface is the reference; default upward: the one flip describes; first: `a`, second: `b`, at every seam and along all of it, whichever way the surfaces face, so no seam is refused for it; flip then takes the other one; no effect with distance alone); flip?: bool (default false: with reference upward, the reference surface is the face whose normal at the middle of the seam points most upward, along the design's +Z when the chamfer is made (tilting its part afterwards, or editing it with both surfaces picked where they were, does not choose again), whichever of a and b it is, chosen at each seam on its own where there are several, so it may be a at one and b at another; a seam across several faces whose edges would not all choose the same surface is refused (distance alone, or reference first or second, builds it); a surface's normal points the way it was made or sewn; where both point upward alike in a tilted part, a is the reference, or the surface with a solid; true: the one pointing most downward, -Z, always the other of the two; no effect with distance alone); trim?: both|first|none (as surface.fillet: both: each surface is cut back and sewn to the bevel, one body under a's name; first: only a, whatever flip says; none: the bevel alone as a new surface body; with a solid, both and first alike cut back only the surface, and the solid is never changed); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). Where they meet along more than one seam, every seam gets its own bevel under the same trim (none: one new body per bevel, as surface.fillet); if one does not fit, nothing is made and the refusal names that seam by a point on it. Each surface must be kept in one piece, as surface.fillet. One undo step; nothing is made if they don't meet, or the bevel does not fit; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
