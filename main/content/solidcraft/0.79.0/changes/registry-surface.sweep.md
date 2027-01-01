{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "surface.sweep — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-surface.sweep.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.sweep.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"sketch?: id|name; curves?: [curve ids] and/or profiles? (as surface.extrude); path_sketch: sketch; path: [curve ids in order] (a path with corners, or 3D curves, gives ruled walls mitred at the corners); path_body?: body name; path_edges?: [points on its edges] (the path is a chain of that body's edges, instead of a sketch's curves); orientation?, twist?, scale?, rails?, rail_fit? (as solid.sweep); whole_curves?: bool (default true: each run of spans of one spline or ellipse is one wall, as surface.extrude's are, not with twist, scale, rails or an orientation direction; false: a wall per span, as surface sweeps saved before it keep); omit_construction?: bool (default true: a construction curve is not swept as a profile, alone or with other curves; the path and the rails are followed either way; a pick of only construction profiles says why nothing was built; false: construction profile curves are swept, as features saved before this keep); stays_surface?: bool (default true: a result whose shells close stays a surface body, which Stitch makes a solid; false: it becomes a solid, as features saved before it keep). A surface body, no caps; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

**0.79.0**

```json
"sketch?: id|name; curves?: [curve ids] and/or profiles? (as surface.extrude) | profile_edges: [[x,y,z]] (points on a body's edges, all round one flat face: they come into a sketch on that face as linked curves, so the sweep follows them) and profile_body?: body name; path_sketch: sketch; path: [curve ids in order] (a path with corners, or 3D curves, gives ruled walls mitred at the corners); path_body?: body name; path_edges?: [points on its edges] (the path is a chain of that body's edges, instead of a sketch's curves); orientation?, twist?, scale?, rails?, rail_fit? (as solid.sweep); whole_curves?: bool (default true: each run of spans of one spline or ellipse is one wall, as surface.extrude's are, not with twist, scale, rails or an orientation by a direction or faces; false: a wall per span, as surface sweeps saved before it keep); omit_construction?: bool (default true: a construction curve is not swept as a profile, alone or with other curves; the path and the rails are followed either way; a pick of only construction profiles says why nothing was built; false: construction profile curves are swept, as features saved before this keep); stays_surface?: bool (default true: a result whose shells close stays a surface body, which Stitch makes a solid; false: it becomes a solid, as features saved before it keep). A surface body, no caps; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
