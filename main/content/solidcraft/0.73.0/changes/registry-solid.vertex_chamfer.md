{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "solid.vertex_chamfer — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-solid.vertex_chamfer.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/solid.vertex_chamfer.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [{"group": "Modify", "in_menu": true, "label": "Vertex Chamfer", "tab": "Model"}] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"vertices: [[x,y,z], …] (a point at each vertex to chamfer: a corner where exactly three straight edges meet; 1 to 1000); distance: expr (how far along each edge from the vertex the cut passes: the plane through those three points takes the corner away, leaving one planar triangle; more than 0, shorter than each edge, and at a corner sharing an edge with another picked corner, their two distances along it shorter than it together); distance2?: expr | distance3?: expr (unequal distances: `distance` goes along the edge leaving the vertex most along X, `distance2` along the one of the other two most along Y, `distance3` along the last; each defaults to `distance`); body?: the body the vertices are on (default: the one nearest the first point). Refused with the reason: a point at no vertex, a vertex picked twice, a vertex with other than three edges or with a curved edge, a distance out of range, overlapping cuts, and a corner that is concave or whose faces are not flat"
```

**0.73.0**

```json
"vertices: [[x,y,z], …] (a point at each vertex to chamfer: a corner where exactly three straight edges meet; 1 to 1000); distance: expr (how far along each edge from the vertex the cut passes: the plane through those three points takes the corner away, leaving one planar triangle; more than 0, at most each edge's length, and at a corner sharing an edge with another picked corner, their two distances along it at most that edge's length together); distance2?: expr | distance3?: expr (unequal distances: `distance` goes along the edge leaving the vertex most along X, `distance2` along the one of the other two most along Y, `distance3` along the last; each defaults to `distance`); body?: the body the vertices are on (default: the one nearest the first point). Refused with the reason: a point at no vertex, a vertex picked twice, a vertex with other than three edges or with a curved edge, a distance out of range, overlapping cuts, and a corner that is concave or whose faces are not flat; name?: string (the feature's name in the timeline; default: a numbered name such as Fillet1); body_name?: string (the new body's name: the first of body_names); body_names?: [string] or one string (the new bodies' names, in the order the feature makes them, after body_name when that is given too; an empty entry keeps the default name; a name another body already has stays with that body, and the new body takes a default name; with the history rolled back, a name a later feature's body has is numbered: `B (2)`; bodies past the last name take numbered names, for most features after the first name: `Rib`, `Rib (2)`, `Rib (3)`…; with keep_removed, the names go to the bodies of the removed material; a feature that makes no new body ignores them). A body name has at most 128 characters and no control character (a line break, a tab)"
```

Native metadata comparison only; runtime compatibility is not verified.
