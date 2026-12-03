{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.54.1",
  "title": "solid.vertex_chamfer — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.54.1/changes/registry-solid.vertex_chamfer.html"
}

**Added** · 0.53.0 → 0.54.1

[Back to version changes](../changes.md)

[Current command](../commands/solid.vertex_chamfer.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "chamfer",
  "id": "solid.vertex_chamfer",
  "label": "Vertex Chamfer",
  "panel": "MODIFY",
  "params": "vertices: [[x,y,z], …] (a point at each vertex to chamfer: a corner where exactly three straight edges meet; 1 to 1000); distance: expr (how far along each edge from the vertex the cut passes: the plane through those three points takes the corner away, leaving one planar triangle; more than 0, shorter than each edge, and at a corner sharing an edge with another picked corner, their two distances along it shorter than it together); distance2?: expr | distance3?: expr (unequal distances: `distance` goes along the edge leaving the vertex most along X, `distance2` along the one of the other two most along Y, `distance3` along the last; each defaults to `distance`); body?: the body the vertices are on (default: the one nearest the first point). Refused with the reason: a point at no vertex, a vertex picked twice, a vertex with other than three edges or with a curved edge, a distance out of range, overlapping cuts, and a corner that is concave or whose faces are not flat",
  "shortcut": null,
  "tab": "SOLID"
}
```

Native metadata comparison only; runtime compatibility is not verified.
