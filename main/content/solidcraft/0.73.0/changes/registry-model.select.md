{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "model.select — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-model.select.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/model.select.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "select",
  "id": "model.select",
  "label": "Find Faces or Edges",
  "panel": "",
  "params": "kind: face|edge; body?: name (default every solid body); type?: plane|cylinder|cone|sphere|torus|spline|other (faces), line|circle|ellipse|polyline|spline|other (edges); normal?: [x,y,z] (faces: planar faces facing this way); axis?: [x,y,z] (faces: cylinders and cones about this axis; edges: straight edges along it, circles about it; either sense); furthest?: [x,y,z] (keep what reaches furthest along it; of faces tied there, those facing it there; of edges, those whose nearest point is furthest too; ties kept: [0,0,1] = a box's top and not its sides; faces must be plane, cylinder or cone); feature?: id|name (faces it made, a copy's by the copying feature; edges of those faces); area?: {min?, max?} (faces, mm²); length?: {min?, max?} (edges, mm); adjacent_to?: [face names] (faces sharing an edge with each; edges bounding each); angle_tolerance?: degrees (default 0.5); mode?: all|one (one: exactly one match, else refused naming every candidate) → {kind, count, matches: [{body, name (persistent), index, point (picks it), type, area|length, normal?, axis?, reach?, reach_nearest?, reach_slack? (with furthest), made_by: [{id, name}], name_exact?}]}. Every filter must hold; furthest applies last. Read-only",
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
