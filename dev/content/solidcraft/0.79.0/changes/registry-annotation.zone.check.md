{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "annotation.zone.check — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-annotation.zone.check.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/annotation.zone.check.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"frame: id; points: [[x, y, z]] measured on the frame's face, in mm in the design's frame, already aligned to the part's datums as the model has them (at most 100000); occurrence?: [occurrence ids from the top down] the placement of the frame's component they were measured on (default: where the frame's face stands); point_uncertainty_mm? (0 to 1000: how far a point can be from the place it stands for, any way; default: the points count as exact) → {frame, verdict: fits|does_not_fit|undecided, reason?, why?, datums, held, free, tolerance_mm, width_mm, width_at_least_mm?, middle: {point, normal}, points, coverage: {parts, measured, empty: [a place on the face in each part without a point]}, worst: [{index, point, deviation_mm}] (up to 10, from the middle plane, positive out of the material)}. width_mm is the least width of a zone with every point in it that keeps what the datums hold (held) and turns and moves only by what they leave free: for flatness any way, for perpendicularity and angularity to one datum about that datum's normal. It fits up to and including the tolerance. For the zones annotation.zone describes. undecided is never a guess, its reason is one of: the status of annotation.zone when it has no zone, too_few_points (fewer than 4, or all on one line), off_the_face (a point is farther than 1 mm and 10 times the tolerance from the face), not_along_the_face (the points are too narrow a strip), missing_sector (a part of the face, of 3 by 3, has no point), uncertainty (it covers the limit), not_settled (the search stopped with the limit between its bounds, or the coordinates have too few digits to tell). Read-only."
```

**0.79.0**

```json
"frame: id; points: [[x, y, z]] measured on the frame's face, in mm in the design's frame, already aligned to the part's datums as the model has them (at most 100000); occurrence?: [occurrence ids from the top down] the placement of the frame's component they were measured on (default: where the frame's face stands); applied_filters?: filters applied before measurement points were supplied, as annotation.frame.add takes them; point_uncertainty_mm? (0 to 1000: how far a point can be from the place it stands for, any way; default: the points count as exact) → {frame, verdict: fits|does_not_fit|undecided, reason?, why?, datums, held, free, tolerance_mm, width_mm, width_at_least_mm?, middle: {point, normal}, points, coverage: {parts, measured, empty: [a place on the face in each part without a point]}, worst: [{index, point, deviation_mm}] (up to 10, from the middle plane, positive out of the material)}. width_mm is the least width of a zone with every point in it that keeps what the datums hold (held) and turns and moves only by what they leave free: for flatness any way, for perpendicularity and angularity to one datum about that datum's normal. It fits up to and including the tolerance. For the zones annotation.zone describes. undecided is never a guess, its reason is one of: the status of annotation.zone when it has no zone, filter_mismatch (the declared filters differ from the frame), too_few_points (fewer than 4, or all on one line), off_the_face (a point is farther than 1 mm and 10 times the tolerance from the face), not_along_the_face (the points are too narrow a strip), missing_sector (a part of the face, of 3 by 3, has no point), uncertainty (it covers the limit), not_settled (the search stopped with the limit between its bounds, or the coordinates have too few digits to tell). Read-only."
```

Native metadata comparison only; runtime compatibility is not verified.
