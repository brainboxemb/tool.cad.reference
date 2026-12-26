{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "inspect.section.measure — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-inspect.section.measure.html"
}

**Added** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

[Current command](../commands/inspect.section.measure.md)

## Native metadata

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "section",
  "id": "inspect.section.measure",
  "label": "Measure Section",
  "panel": "",
  "params": "plane: XY|XZ|YZ | construction plane name or id | {origin, normal}; offset?: expr or at?: expr, which move it as in inspect.section; bodies?: [world body names] (default: the visible bodies the plane cuts; a named body is measured hidden or not, and listed with area 0 when the plane misses it) → the area of the cut, from the exact faces: area_mm2 (every body's summed), bodies: [{body, area_mm2, perimeter_mm (outer loops and holes), region_count, regions: [{area_mm2, perimeter_mm, centroid: [x,y,z] in the world, holes}]}], unmeasured: [{body, reason}] (mesh bodies, open bodies and sections that can't be read exactly: they are left out of area_mm2). A plane within 1e-6 mm of a flat face, on either side, measures that face. Shows nothing and changes nothing: the section on show stays",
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
