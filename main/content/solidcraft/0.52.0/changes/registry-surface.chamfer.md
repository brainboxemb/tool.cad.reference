{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "surface.chamfer — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/registry-surface.chamfer.html"
}

**Added** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.chamfer.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_fillet",
  "id": "surface.chamfer",
  "label": "Surface Chamfer",
  "panel": "MODIFY",
  "params": "a, b: {body, point} (two surface bodies of one face each, in either order, a point [x,y,z] mm on each face; the points pick the side of the other surface that is kept; a point the bevel would cut away is refused); distance: expr (length > 0; alone: how far back along each surface the bevel reaches; with distance2 or angle: along the reference surface); distance2?: expr (length > 0: how far back along the other surface, not the reference) or angle?: expr (strictly between 0 and 180 deg: the angle the bevel makes with the reference surface), not both; flip?: bool (default false: the reference surface is the face whose normal at the middle of the seam points most upward, +Z, whichever of a and b it is; true: the one pointing most downward, -Z; no effect with distance alone); trim?: both|first|none (as surface.fillet: both: each surface is cut back and sewn to the bevel, one body under a's name; first: only a, whatever flip says; none: the bevel alone as a new surface body); extend?: bool (default false; true extends a surface that stops short of the other so that they meet). The two surfaces must meet along one seam: more than one seam is refused. One undo step; nothing is made if the surfaces don't meet, or the bevel does not fit",
  "shortcut": null,
  "tab": "SURFACE"
}
```

Native metadata comparison only; runtime compatibility is not verified.
