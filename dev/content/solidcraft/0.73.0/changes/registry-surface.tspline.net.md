{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "surface.tspline.net — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-surface.tspline.net.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/surface.tspline.net.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_tspline",
  "id": "surface.tspline.net",
  "label": "Read T-spline Net",
  "panel": "",
  "params": "feature: id|name of a T-spline Surface. Returns its control points in world coordinates (with a side attached, as the sheet shown fits them to the chains), the net's lines between them, and each grid square a refinement can split, by the parameter point at its middle and the surface's point there, with its chart and the star point in whose rings it lies (null elsewhere); stars: [{point, valence}], the star points, none unless the cage has several charts; sides: [{chart, side, run, points}], the sheet's sides, each chart side not joined to another with the cage points along it and run: {chart, side}, the side of the sheet it lies on as attach names it (chart sides with the same run are one side of the sheet; null for a loop round a ring, which does not attach yet); locked: one flag per point, set where an attached side sets the point; weights: one per point; attached: [{chart, side, order, to: edges|curves}]; flips: [{chart, side, at, into, faces: [continued, other], pinned}], one per attached edge with two faces at g1 and g2 (the face it continues), in world coordinates; chain_edges: [{chart, side, at, order, own}], every edge of the attached chains of edges once, at its middle in world coordinates, with the order the side meets it at, own where surface.tspline.edge_order gave it one; attachable: [body names], the bodies a side may attach to, those in the model before the feature in the timeline; attachable_sketches: [sketch ids], the sketches whose curves a side may attach to, likewise.",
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
