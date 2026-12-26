{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.attach — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.tspline.attach.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.attach.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.attach",
  "label": "Attach T-spline Side",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface; side: s0|s1|t0|t1 (s0 the first grid line along s, s1 the last; t0, t1 the same along t); chart?: the chart whose side it is (default 0; on a cage of several charts, any chart side of a side of the sheet names the whole side, a run of chart sides between two corners of the sheet, saved and replied as `side: {chart, side}` by the run's lowest chart, as the net's `sides[].run`); edges?: [[x,y,z]] world points on an open chain of another body's edges, one or more per edge (left out, an attached side keeps its body, edges and pinned faces and only its order changes; a side not attached needs them); order: g0|g1|g2 (g0: the side runs along the chain; g1: also tangent to the faces beside it; g2: also matching their curvature; the orders the kernel builds, g0 only where the cage is linear across the side: s0 and s1 by its degree along s, t0 and t1 along t, and g0 only for sketch curves); body?: the body whose edges they are (default: the body with an edge at the first point); it must be in the model before the T-spline in the timeline (the net's `attachable`): a body made after it is refused, naming the feature that makes it, and the T-spline is never moved for you; curves?: [{sketch: id|name, curve: id}] sketch curves (planar or 3D) the side runs along at g0, in place of `edges` and `body` (not both), in any order and either way round, running end to end as one open chain, each sketch in the model before the T-spline (the net's `attachable_sketches`), each curve kept by its sketch and id so the side follows edits of the sketch. Sets or replaces that side's attachment. The cage is refined where the side needs it (the surface does not change), then the points along the side are fitted to the chain and saved as fitted; they follow the chain on every rebuild and are locked against moves. The chain's edges are kept by their persistent names, as a fillet keeps its edges, so the side follows any change that keeps them; an edge that is gone fails the sheet, asking for the side's edges to be picked again.",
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
