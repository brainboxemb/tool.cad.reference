{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.loft — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.loft.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.loft.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Create", "in_menu": false, "label": "Loft", "tab": "Surface"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"sections: [{sketch, curves?: [curve ids], profiles?} | {body, edges: [[x,y,z]]}] (2…50 in order; each one chain: a profile without holes, or curves meeting end to end, planar or of a 3D sketch; all open or all closed (all open with a 3D sketch curve); a body edge chain takes the face the chain bounds as the surface the end repeats); continuity?: [g0|g1|g2|g3, g0|g1|g2|g3] (each end, default g0: how much of the surface at the first and last section the loft repeats — the tangent plane, the curvature, or how that curvature changes); crown?: [number, number] (default 0: how full each end leaves, -0.9 flattest to 3 fullest); rails?, rail_fit? (as solid.loft; sketch sections, both ends g0); connectors?, leave? (as solid.loft; planar sketch sections, both ends g0; on open sections each connector also splits the sections into strips that pair); faced?: bool (default true: through planar sketch sections, the walls face out of the region closed sections bound, as solid.loft's faces do, and an open section's direction crossed with its sketch normal, as surface.extrude's; false: each wall along its skinned surface's normal, as surface lofts saved before it keep); sampled_ends?: bool (default false: ends above g0 through planar sketch sections leave square to their sections' planes, meeting the straight extrusion of the section with the continuity asked, exactly, as solid.loft's; true: towards the next section's centre, sampled, as surface lofts saved before it keep); name?, body_name? (a surface body: ruled between two sections, smooth through three or more; no caps); stays_surface?: bool (default true: a result whose shells close stays a surface body, which Stitch makes a solid; false: it becomes a solid, as features saved before it keep)"
```

**0.73.0**

```json
"sections: [{sketch, curves?: [curve ids], profiles?} | {body, edges: [[x,y,z]]}] (2…50 in order; each one chain: a profile without holes, or curves meeting end to end, planar or of a 3D sketch; a planar sketch's open curves are taken only where `curves` lists them, its closed profile by default; all open or all closed (closed ones with a 3D sketch curve: both ends g0, no rails); a body edge chain takes the face the chain bounds as the surface the end repeats); continuity?: [g0|g1|g2|g3, g0|g1|g2|g3] (each end, default g0: how much of the surface at the first and last section the loft repeats — the tangent plane, the curvature, or how that curvature changes); crown?: [number, number] (default 0: how full each end leaves, -0.9 flattest to 3 fullest); rails?, rail_fit? (as solid.loft; sketch sections, both ends g0); centerline?: {sketch, curves: [ids in order]} (as solid.loft; closed sections of planar sketches, both ends g0, not with rails, connectors or leave); connectors? (as solid.loft; sketch sections, both ends g0: planar ones, and open ones drawn in 3D sketches, those without rails; closed sections with a 3D sketch curve take none yet; on open sections each connector also splits the sections into strips that pair), leave? (as solid.loft; planar sketch sections only, both ends g0); faced?: bool (default true: through sketch sections, the walls face out of the region closed sections bound, as solid.loft's faces do, and an open section's direction crossed with its sketch normal, as surface.extrude's; false: each wall along its skinned surface's normal, as surface lofts saved before it keep); sampled_ends?: bool (default false: ends above g0 through planar sketch sections leave square to their sections' planes, meeting the straight extrusion of the section with the continuity asked, exactly, as solid.loft's; true: towards the next section's centre, sampled, as surface lofts saved before it keep); sampled_sections?: bool (default false: sections drawn in a 3D sketch, both ends g0, are lofted through their own curves exactly, with or without rails, an open loft without rails that the exact loft cannot build (past its size limits, a strip of no area, any other refusal) blended with a warning saying why; true, open sections without rails: blended through points sampled along each section, which rounds their corners, as surface lofts saved before it keep; closed sections are always exact, and so is a loft with connectors, which is never blended); stays_surface?: bool (default true: a result whose shells close stays a surface body, which Stitch makes a solid; false: it becomes a solid, as features saved before it keep). A surface body: ruled between two sections, smooth through three or more; no caps; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
