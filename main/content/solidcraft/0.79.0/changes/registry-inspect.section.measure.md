{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.section.measure — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-inspect.section.measure.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.section.measure.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"plane: XY|XZ|YZ | construction plane name or id | {origin, normal}; offset?: expr or at?: expr, which move it as in inspect.section; bodies?: [world body names] (default: the visible bodies the plane cuts; a named body is measured hidden or not, and listed with area 0 when the plane misses it) → the area of the cut, from the exact faces: area_mm2 (every body's summed), bodies: [{body, area_mm2, perimeter_mm (outer loops and holes), region_count, regions: [{area_mm2, perimeter_mm, centroid: [x,y,z] in the world, holes}]}], unmeasured: [{body, reason}] (mesh bodies, open bodies and sections that can't be read exactly: they are left out of area_mm2). A plane within 1e-6 mm of a flat face, on either side, measures that face. Shows nothing and changes nothing: the section on show stays"
```

**0.79.0**

```json
"plane: XY|XZ|YZ | construction plane name or id | {origin, normal}; offset?: expr or at?: expr, which move it as in inspect.section; bodies?: [world body names] (default: the visible bodies the plane cuts; a named body is measured hidden or not, and listed with area 0 when the plane misses it) → the area of the cut, from the exact faces: area_mm2 (every body's summed), bodies: [{body, area_mm2, perimeter_mm (outer loops and holes), region_count, centroid?, second_moments?: {ixx_mm4, iyy_mm4, ixy_mm4} (its regions together, about axes through that centroid along the reply's x_axis and y_axis), regions: [{area_mm2, perimeter_mm, centroid: [x,y,z] in the world, holes, second_moments (about its own centroid)}]}], unmeasured: [{body, reason}] (mesh bodies, open bodies and sections that can't be read exactly: they are left out of area_mm2). A plane within 1e-6 mm of a flat face, on either side, measures that face. Shows nothing and changes nothing: the section on show stays"
```

Native metadata comparison only; runtime compatibility is not verified.
