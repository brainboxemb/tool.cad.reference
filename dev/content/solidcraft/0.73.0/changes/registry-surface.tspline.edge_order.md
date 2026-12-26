{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.edge_order — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.tspline.edge_order.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.edge_order.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.edge_order",
  "label": "Set T-spline Edge Continuity",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface; side: s0|s1|t0|t1, a side attached to a body's edges; chart?: its chart (default 0; any chart side of the side of the sheet, as for attach); edge: [x,y,z] world point on an edge of its chain (the net's chain_edges[].at); order: g0|g1|g2 (or as_face, below), how the side meets the faces beside that edge alone (the orders attach builds; g1 and g2 where the cage is cubic across the side). The side is eased from one edge's order to the next over about one cage square past the vertex between them, so it stays smooth there; every other edge keeps its order. The side's own order takes the edge's own order away. The edge is kept by its persistent name, as the chain's edges are, so it keeps its order through upstream changes that keep it, and an edge the chain no longer holds loses it. A side along sketch curves takes g0 only: a higher order is refused with the reason. For a T-spline made by surface.tspline.fill or surface.tspline.replace, whose sides are always attached, `side` and `edge` may be left out: with `edge`, that edge of the opening or face alone changes; with `side` alone, every edge along that side; with neither, all of them. An edge is changed whole, also where a mark cuts it between two sides. order as_face lets a replacement meet its edges as the old face did (one edge or side only while the rest follow it: the net's fill_continuity.order is as_face). The layout stays; points you moved keep their places wherever they stay free, and the reply's refitted counts those that could not (g2 holds the first inner row too, g1 only the edge); an unshaped surface takes the smooth start of its new orders. Refused where the grid is so coarse that the sides would hold every point (split its squares first).",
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
