{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "inspect.measure — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-inspect.measure.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/inspect.measure.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"bodies?: [names] (default all); within?: {min:[x,y,z], max:[x,y,z]} (world mm); mode?: intersects|inside (default intersects, includes touching); names_only?: bool (each world body's name and its definition's, nothing measured); count_only?: bool (only body_count of matching bodies, nothing listed or measured); summary?: bool (per body only name, volume_mm3, bbox, faces and closed, plus total.volume_mm3 and total.bbox); limit?: integer (>=1, page the bodies list, adding offset and truncated while body_count keeps the total matching count and total sums the page); offset?: integer (>=0, skip this many matching bodies first) → closed per body; volume_mm3, center_of_mass, density_g_cm3 and mass_g only for closed, consistently oriented bodies (mass_g 0 for a body left out of the mass, body.mass); area, bbox and counts for all; total.bbox is the union of measured body boxes in the page (omitted when none); total.open_bodies_skipped counts bodies excluded from volume/mass totals; unmeasured_bodies?: [{body, reason}] and warnings? name bodies that could not be measured at all (left out of every total); warnings? also says when an assembly deeper than 64 levels or with more than 100000 placements leaves bodies out of body_count and the totals; or items: [1-2 selections, or 3-64 round edges or cylinder faces with parallel axes] (face/edge: type, body, and point on it or index from model.faces/model.edges, or both) → length/area/volume; a face's perimeter_mm, with outer_perimeter_mm and inner_perimeter_mm on a flat face with holes; area_moments of a flat face {centroid, x_axis, y_axis, ixx_mm4, iyy_mm4, ixy_mm4} about its centroid, with a straight edge along the face as the second item the X axis runs along that edge; diameter, radius, circumference or arc_length/angle_deg of circles, arcs and cylinders; slot sizes; min (distance_mm, from, to), max, center_distance (centre to centre, or from an axis) and angle; three or more round items (a row of holes, a bolt circle): spacing {pattern: line|circle|none, order, gaps (centre to centre, in order along the row or round the circle), span, even, pitch, odd_gaps, and for a circle pcd, pcd_center, angle_deg}"
```

**0.79.0**

```json
"bodies?: [names] (default all), or body?: name for one; within?: {min:[x,y,z], max:[x,y,z]} (world mm); mode?: intersects|inside (default intersects, includes touching); names_only?: bool (each world body's name and its definition's, nothing measured); count_only?: bool (only body_count of matching bodies, nothing listed or measured); summary?: bool (per body only name, volume_mm3, bbox, faces and closed, plus total.volume_mm3 and total.bbox); limit?: integer (>=1, page the bodies list, adding offset and truncated while body_count keeps the total matching count and total sums the page); offset?: integer (>=0, skip this many matching bodies first) → closed per body; volume_mm3, center_of_mass, density_g_cm3 and mass_g only for closed, consistently oriented bodies (mass_g 0 for a body left out of the mass, body.mass); area, bbox and counts for all; total.bbox is the union of measured body boxes in the page (omitted when none); total.open_bodies_skipped counts bodies excluded from volume/mass totals; unmeasured_bodies?: [{body, reason}] and warnings? name bodies that could not be measured at all (left out of every total); warnings? also says when an assembly deeper than 64 levels or with more than 100000 placements leaves bodies out of body_count and the totals; or items: [1-2 selections, or 3-64 round edges or cylinder faces with parallel axes] (face/edge: type, body, and point on it or index from model.faces/model.edges, or both) → length/area/volume; a face's perimeter_mm, with outer_perimeter_mm and inner_perimeter_mm on a flat face with holes; area_moments of a flat face {centroid, x_axis, y_axis, ixx_mm4, iyy_mm4, ixy_mm4} about its centroid, with a straight edge along the face as the second item the X axis runs along that edge; diameter, radius, circumference or arc_length/angle_deg of circles, arcs and cylinders, diameter and radius of a flat face bounded by one circle; slot sizes; min (distance_mm, from, to), max, center_distance (centre to centre, or from an axis) and angle; part_offsets for two faces on one placed part (path, name and signed delta, max_delta or center_delta in its axes, mm); three or more round items (a row of holes, a bolt circle): spacing {pattern: line|circle|none, order, gaps (centre to centre, in order along the row or round the circle), span, even, pitch, odd_gaps, and for a circle pcd, pcd_center, angle_deg}"
```

Native metadata comparison only; runtime compatibility is not verified.
