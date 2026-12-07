{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.57.0",
  "title": "route.check — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.57.0/changes/registry-route.check.html"
}

**Changed** · 0.56.0 → 0.57.0

[Back to version changes](../changes.md)

[Previous command](../../0.56.0/commands/route.check.md)

[Current command](../commands/route.check.md)

## Registry fields

| Field or JSON Pointer | 0.56.0 | 0.57.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` state ` | **Not present** | ` {"checked": null, "pressed": false} ` |

#### Value pair 1: ` params `

**0.56.0**

```json
"anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true: the cable may round past this corner at its radius, instead of passing through it (only a corner between two spans, and it needs a radius: the anchor's own or the route's)}…] (2…64, in order along the route); radius?: the bend radius every anchor without its own allows (mm, above 0); od?: the cable's outside diameter (mm, above 0), with against: [parts] the tube around the route is checked against (the parts the anchors sit on usually stay out: the cable passes through their glands); cut_length?: the length the cable is cut to (mm, above 0): the spare length at every pose, and the deepest slack loop a span forms with it; budget_s?: seconds the clearance check runs for (above 0, at most 86400; past it it stops with what it found); study: id|name, or joint: id|name with from and to (degrees for angles, mm for distances, or expressions) and index? (which value, default 0); samples? (2…500, default the study's steps + 1, or 100) → anchors, samples, lengths_mm, length {min_mm, max_mm, swing_mm}, worst {sample, length_mm}, shortest {sample, length_mm}, turns [{anchor, max_deg, at_sample, radius_mm?, arc_mm?, bulge_mm?}], stopped_at, stopped_by_loop, stopped_by_contact, excess_mm?, slack_loop? {span, at_sample, depth_mm}?, rounded? {corners: [the anchors marked `round`], samples: [{result: fits, sample, length_mm: the centreline with the corners rounded, at their radii} | {result: short_span, sample, span, deficit_mm} | {result: unrounded_corner, sample, corner, reason: fold_back|coincident} | {result: unresolved_span, sample, span, within_mm: the span's straight is within this of what the arcs need} | {result: unresolved_corner, sample, corner, reason: reversal|coincident}] (each pose the motion reached; an arc takes its straight off each span it joins, and a span between two rounded corners holds both), length? {min_mm, max_mm, swing_mm} (only when every reached pose fits)}, clearance? {min_mm, at_sample, part, at, stopped_at?} (sampled surface gap only, not a collision certificate; the design is not changed)"
```

**0.57.0**

```json
"route: a saved route, by id or name — or anchors: [{occurrence: id|name or occurrence path, point: [x,y,z] world point on it, radius?: mm, round?: true: the cable may round past this corner at its radius, instead of passing through it (only a corner between two spans, and it needs a radius: the anchor's own or the call's)}…] (2…64, in order along the route) — one of the two, not both; radius?: the bend radius every anchor without its own allows (mm, above 0); saved rounded corners keep their own radii; od?: the cable's outside diameter (mm, above 0), only with against: [parts] the tube around the route is checked against. With `against`, a saved route's own diameter stands in when `od` is left out (the parts the anchors sit on usually stay out: the cable passes through their glands); cut_length?: the length the cable is cut to (mm, above 0): the spare length at every pose, and the deepest slack loop a span forms with it; budget_s?: seconds the clearance check runs for (above 0, at most 86400; past it it stops with what it found); study: id|name, or joint: id|name with from and to (degrees for angles, mm for distances, or expressions) and index? (which value, default 0); samples? (2…500, default the study's steps + 1, or 100) → anchors, samples, lengths_mm, length {min_mm, max_mm, swing_mm}, worst {sample, length_mm}, shortest {sample, length_mm}, turns [{anchor, max_deg, at_sample, radius_mm?, arc_mm?, bulge_mm?}], stopped_at, stopped_by_loop, stopped_by_contact, excess_mm?, slack_loop? {span, at_sample, depth_mm}?, rounded? {corners: [the anchors marked `round`], samples: [{result: fits, sample, length_mm: the centreline with the corners rounded, at their radii} | {result: short_span, sample, span, deficit_mm} | {result: unrounded_corner, sample, corner, reason: fold_back|coincident} | {result: unresolved_span, sample, span, within_mm: the span's straight is within this of what the arcs need} | {result: unresolved_corner, sample, corner, reason: reversal|coincident}] (each pose the motion reached; an arc takes its straight off each span it joins, and a span between two rounded corners holds both), length? {min_mm, max_mm, swing_mm} (only when every reached pose fits)}, clearance? {min_mm, at_sample, part, at, stopped_at?} (sampled surface gap only, not a collision certificate; the design is not changed)"
```

Native metadata comparison only; runtime compatibility is not verified.
