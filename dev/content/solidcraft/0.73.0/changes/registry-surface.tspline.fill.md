{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.fill — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.tspline.fill.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.fill.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.fill",
  "label": "Fill Opening",
  "panel": "",
  "params": "edges: [[x,y,z]] world points on the edges round one opening of one body, one or more per edge, in any order (open edges of a sheet, or a solid's edges round a pocket or a hole), each kept by its persistent name; the loops they make are the opening's rim and, inside it, its holes (an island in a pocket), told apart by how they nest; body?: the body whose edges they are (default: the body with an edge at the points), in the model before the feature; order?: g0|g1|g2 (default g1, tangent to the faces beside the rim; g0 for a linear cage); orders?: [{edge: [x,y,z], order}] rim edges with their own continuity, eased from one to the next over about one cage square; corners?: [{at: [x,y,z], as: corner|straight}] marks on rim edges, each made a vertex of the layout (corner: a corner there, or where the rim runs on smoothly a turn of the grid; straight: a corner made straight), kept by their edges' names (surface.tspline.mark changes them later); spans?: 2 to 16 cage squares along each side of a region (default 2; the layout may raise it, an O-grid or a lens to 3, and to 4 where an edge is g1 and the layout has star points); degree?: 1|3 (default 3; 1: flat squares, g0 only); join?: bool (default true: the fill is sewn into the body, which keeps its name, and a lid on a solid's pocket fills the pocket; false: a sheet of its own). The kernel lays the cage out for the loop's corners (one region for four corners, a fan round a star point for more, an O-grid for none, a ring round one hole, pieces round more), starts it smooth inside and meets the rim exactly at each edge's order. Refused, in the kernel's words with a way out: edges that do not close loops, separate openings at once (fill each on its own), a hole touching the rim or loops whose outlines meet, a rim over several bodies, a cusp or slit, a rim with one corner, a corner the fill can't leave smoothly, a rim edge it can't be sewn along with join. Returns the feature, layout {family (o_grid, corner_ring, lens, fan, one_chart, cut, ring, pieces), charts, stars: [{at, valence}], corners, splits, split_vertices, passed_reflex, degenerate_corners: [{at, holds}]} and seams: [{chart, side, exact, gap, angle_deg}]; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)",
  "ribbon": [],
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

Native metadata comparison only; runtime compatibility is not verified.
