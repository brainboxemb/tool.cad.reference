{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.extend — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.extend.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/surface.extend.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Edit", "in_menu": false, "label": "Extend", "tab": "Surface"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"body: surface name; edges: [[x,y,z]] (points on boundary edges to push out); distance: expr (unless up_to); mode?: natural (the surface itself continued: a B-spline's end spans continued, which keeps planes and surfaces of revolution on themselves; the default) | tangent (the face continued tangent to its surface across the edge, G1) | curvature (continued keeping the surface's curvature across the edge too, G2) | law (a ruled strip built from the picked edges themselves, one chain of them, so trimmed edges extend too; it leaves the edge at `angle` to the surface); angle?: expr (law only, default 0 deg: tangent to the surface; positive turns the strip toward the side the face's normal points to; strictly between -90 and 90 deg); up_to?: plane (XY|XZ|YZ|plane name|{origin, normal}) | {body, point} (a face, its surface extended) | {body} (a whole body, where the surface first runs into any of its faces; natural or law: a law strip stops there) | \"bounds\" (natural: back to the surface's own bounds, undoing a trim); neighbours?: bool (default true: the edges next to an extended edge are lengthened to meet it; false: the extension's sides run square to the edge); stays_surface?: bool (default true: a result whose shells close stays a surface body, which Stitch makes a solid; false: it becomes a solid, as features saved before it keep)"
```

**0.73.0**

```json
"body: surface name; edges: [[x,y,z]] (points on boundary edges to push out); distance: expr (unless up_to; ignored with one: a strip's end edge at a base's corner whose next edge carries another strip grows by it alone, its side running on free past the corner, out of the faces round it); mode?: natural (the surface itself continued: a B-spline's end spans continued, which keeps planes and surfaces of revolution on themselves; the default) | tangent (the face continued flat, tangent to its surface across the edge, G1: straight along the tangent there, never bending) | curvature (continued keeping the surface's curvature across the edge too, G2); natural, tangent and curvature extend a trimmed edge of a curved face too: the edge moved across the surface, its neighbours carried on along the surface to meet it (always, whatever neighbours says), the surface continued where the new edge passes its bounds (a cone, sphere or torus as itself in every mode), refused where the moved edge would fold over itself (a distance past its radius of curvature on the surface) or a neighbour meets it at less than 30 deg | law (a ruled strip built from the picked edges themselves, one chain of them, so trimmed edges extend too; it leaves the edge at `angle` to the surface); angle?: expr (law only, default 0 deg: tangent to the surface; positive turns the strip toward the side the face's normal points to; between -90 and 90 deg, both included: 90 deg is perpendicular to the surface, on the side the face's normal points to, -90 deg on the other); up_to?: plane (XY|XZ|YZ|plane name|{origin, normal}) | {body, point} (a face, its surface extended) | {body} (a whole body, where the surface first runs into any of its faces; natural or law: a law strip stops there; where the body is smaller than the extension, the surfaces of the faces it meets first are extended for the cut, as with {body, point}) | \"bounds\" (natural: back to the surface's own bounds, undoing a trim) | \"each_other\" (extend two faces at each other: `edges` picks exactly two edges, the end edge of each of two faces at a corner they share, as two law strips off a base's two edges at its corner; each face is continued in its own surface past its edge (natural, tangent or curvature, not law) until it reaches the other's surface, both are cut where they meet and sewn there: the joint runs from the corner up to the shorter face's top, and the taller keeps its part above that; refused, with the reason, when the two don't meet past their end edges within 4 times the body's size, when the meeting would cut into either face, when a face's side at either end of its end edge would run across or along a face round it, or when a face beside a side would have to grow too; `distance` and `neighbours` are not used); extend_target?: bool (default false; with up_to {body}: the faces of that body the extension stops on grow too, their surfaces continued, so the two meet all along the extension's far end; a surface body's faces only, a solid's are refused); neighbours?: bool (default true: the edges next to an extended edge are lengthened to meet it; false: the extension's sides run square to the edge); stays_surface?: bool (default true: a result whose shells close stays a surface body, which Stitch makes a solid; false: it becomes a solid, as features saved before it keep); name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
