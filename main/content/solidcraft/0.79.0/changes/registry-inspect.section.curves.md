{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.section.curves — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-inspect.section.curves.html"
}

**Added** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.section.curves.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "section",
  "id": "inspect.section.curves",
  "label": "Section Curves",
  "panel": "",
  "params": "bodies: 1-256 body names; planes: 1-256 of {plane: XY|XZ|YZ | construction plane name or id | {origin?, normal} (three numbers each, no axis name), offset?: expr or at?: expr, which move it as in inspect.section (offset runs against the normal)}; sample_tolerance?: expr, 1e-6 to 10 mm (default 0.01 mm), the most a polyline may stray from its segment, but never finer than a millionth of an arc's radius → bodies: [{body, planes: [{frame: {origin, x_dir, y_dir, normal} (world, mm), regions: [{area, outer, holes}]}]}] for each plane in the order given, unmeasured: [{body, plane (its index in planes, from 0), reason}], sample_tolerance (mm). A loop is {signed_area, segments}: the outer loop runs counter-clockwise (area > 0), holes clockwise (area < 0), area of a region = outer less holes, in mm2. Coordinates are in the plane's own frame (world = origin + u*x_dir + v*y_dir). Each segment is exact and has a `polyline` of sampled points: line {a, b}; arc {center, radius, start_angle, end_angle, sweep, direction: ccw|cw} (radians); cubic {p0..p3}; conic {a, apex, b, w} (end weights 1); bezier {degree, points}. A plane that misses the body gives no regions ([]); a cut that can't be read exactly, or of a mesh or open body, has regions null and its reason in unmeasured. Read only: the section view and the design are unchanged",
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
