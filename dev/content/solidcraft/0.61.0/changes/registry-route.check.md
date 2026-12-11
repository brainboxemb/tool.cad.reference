{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "route.check — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-route.check.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/route.check.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"route: a saved route, by id or name — or anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true: the cable may round past this corner at its radius, instead of passing through it (only a corner between two spans, and it needs a radius: the anchor's own or the call's)}…] (2…64, in order along the route) — one of the two, not both; radius?: the bend radius every anchor without its own allows (mm, above 0); saved rounded corners keep their own radii; od?: the cable's outside diameter (mm, above 0), only with against: [parts] the tube around the route is checked against. With `against`, a saved route's own diameter stands in when `od` is left out (the parts the anchors sit on usually stay out: the cable passes through their glands); cut_length?: the length the cable is cut to (mm, above 0): the spare length at every pose, and the deepest slack loop a span forms with it; budget_s?: seconds the clearance check runs for (above 0, at most 86400; past it it stops with what it found); study: id|name, or joint: id|name with from and to (degrees for angles, mm for distances, or expressions) and index? (which value, default 0); samples? (2…500, default the study's steps + 1, or 100) → anchors, samples, lengths_mm, length {min_mm, max_mm, swing_mm}, worst {sample, length_mm}, shortest {sample, length_mm}, turns [{anchor, max_deg, at_sample, radius_mm?, arc_mm?, bulge_mm?}], stopped_at, stopped_by_loop, stopped_by_contact, excess_mm?, slack_loop? {span, at_sample, depth_mm}?, rounded? {corners: [the anchors marked `round`], samples: [{result: fits, sample, length_mm: the centreline with the corners rounded, at their radii} | {result: short_span, sample, span, deficit_mm} | {result: unrounded_corner, sample, corner, reason: fold_back|coincident} | {result: unresolved_span, sample, span, within_mm: the span's straight is within this of what the arcs need} | {result: unresolved_corner, sample, corner, reason: reversal|coincident}] (each pose the motion reached; an arc takes its straight off each span it joins, and a span between two rounded corners holds both), length? {min_mm, max_mm, swing_mm} (only when every reached pose fits)}, clearance? {min_mm, at_sample, part, at, stopped_at?} (sampled surface gap only, not a collision certificate; the design is not changed)"
```

**0.61.0**

```json
"route: a saved route, by id or name — or anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true: the cable may round past this corner at its radius, instead of passing through it (only a corner between two spans, and it needs a radius: the anchor's own or the call's)}…] (2…64, in order along the route) — one of the two, not both; radius?: the bend radius every anchor without its own allows (mm, above 0); saved rounded corners keep their own radii; od?: the cable's outside diameter (mm, above 0), only with against: [parts] the tube around the route is checked against, or solved_against: [parts] the solved cable's body is checked for overlap. With either, a saved route's own diameter stands in when `od` is left out (the parts the anchors sit on usually stay out: the cable passes through their glands); against: [parts] the tube around the anchor polyline is checked against (a sampled surface gap, not a collision certificate); solved_against: [parts] the body the route's lengths solve at each reached pose is checked for overlap against (needs the lengths; poses not reached, shapes not solved and bodies not built are reported as not checked, never as clear; not with `against` — call twice to compare); wall?: {occurrence: id|name or occurrence path, point: [x,y,z] on the plane, normal: [x,y,z] naming the cable's own side} — a planar wall the cable leans on, read where the part places it and turning with it: the solve at each reached pose finds the cable's equilibrium leaning on it (one touch, pushed and never pulled; a dip the cable would take along a stretch is refused with the reason, never passed off as clear); the bends, the self-contact and `solved_against` all read the leaned shape (shape.wall says what the cable did at each pose: free | contact {at} | unsupported {reason} | not_solved); cut_length?: the length the cable is cut to (mm, above 0): the spare length at every pose, and the deepest slack loop a span forms with it; budget_s?: seconds the clearance and overlap checks run for (above 0, at most 86400; past them they stop with what they found); study: id|name, or joint: id|name with from and to (degrees for angles, mm for distances, or expressions) and index? (which value, default 0); samples? (2…500, default the study's steps + 1, or 100) → anchors, samples, lengths_mm, length {min_mm, max_mm, swing_mm}, worst {sample, length_mm}, shortest {sample, length_mm}, turns [{anchor, max_deg, at_sample, radius_mm?, arc_mm?, bulge_mm?}], stopped_at, stopped_by_loop, stopped_by_contact, excess_mm?, slack_loop? {span, at_sample, depth_mm}?, rounded? {corners: [the anchors marked `round`], samples: [{result: fits, sample, length_mm: the centreline with the corners rounded, at their radii} | {result: short_span, sample, span, deficit_mm} | {result: unrounded_corner, sample, corner, reason: fold_back|coincident} | {result: unresolved_span, sample, span, within_mm: the span's straight is within this of what the arcs need} | {result: unresolved_corner, sample, corner, reason: reversal|coincident}] (each pose the motion reached; an arc takes its straight off each span it joins, and a span between two rounded corners holds both), length? {min_mm, max_mm, swing_mm} (only when every reached pose fits)}, clearance? {min_mm, at_sample, part, at, stopped_at?} (sampled surface gap only, not a collision certificate), shape? (with lengths: the call's `lengths` for `anchors` — one a span in mm, with each anchor's direction? and slides? as `route.create` takes them — or a saved route's own: the curve of least bending through the anchors that holds the lengths, solved at every pose from the one before) {samples: [{result: solved, sample, tightest_mm} | {result: too_short, sample, first, last, deficit_mm} | {result: unsettled, sample, residual_mm}], tightest: {sample, span, radius_mm, at}, poses_below_radius? (with `radius`), self_contact? (with an od: {sample, distance_mm, at} or null)}, solved_interference? (with `solved_against`) {samples: [{sample, requested: [{joint, values}], reached: [{joint, values}], unbuilt?: why no cable body stands at the pose, parts: [{part, body, result: overlap|no_overlap|uncertain|unchecked, reason?, volume_mm3?}]}] (every pose the motion reached; past `stopped_at` none were visited), decided, undecided} (the design is not changed)"
```

Native metadata comparison only; runtime compatibility is not verified.
