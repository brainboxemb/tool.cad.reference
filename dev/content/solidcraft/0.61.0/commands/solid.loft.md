{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "solid.loft",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/solid.loft.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/solid.loft.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/solid.loft.json)

Loft

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (4779e45a)](https://github.com/tangency-labs/solidcraft/tree/4779e45a4dc7e81bded1b43a708281fc55cd3988)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | sections: \[\{sketch, profiles?\} \| \{sketch, point: id, tip?: pointed\|tangent\} (the loft closes at the sketch point: pointed, the default, in an apex; tangent in a dome that reaches the point tangent to the plane through it parallel to the profile's sketch plane, not with rails) \| \{face: \[x,y,z\], body?\} (a planar face of a body: its outline, which follows the face)\] (2…50, in order; matching hole counts, no holes at an apex); |
| 2 | rails?: \[\{sketch, curves: \[ids in order\]\}\] (1…16 guide rails from the first section to the last, through every section's outline: the loft follows them between the sections, passing through every rail; not with sections that have holes; to an apex too); |
| 3 | rail\_fit?: scale\|stretch (one or two rails; with three or more it has no effect: each section is warped between them to pass through them all; default scale: with one rail the sections grow evenly with the rail's distance from their middle, with two with the distance between the rails; stretch: only that way. A side whose edge lies in one plane in every section (within 1e-9 of the loft's size; a half body's face on its symmetry plane, a flat bottom) stays in that plane when one of one or two rails lies in it (planes in at most two directions): the sections are sized along and across the plane instead of turned: with one rail as rail\_fit says (scale: the rail's size both ways; stretch: each way its share of the stretch toward the rail), with two rails each way by their distance that way, and rail\_fit only decides a way the two rails do not set; where that sizing cannot keep every such plane and follow the rails the sections turn as described: a rail crossing a kept plane, two rails almost level (under 1/1000 of their distance) along a way they move apart, or two kept planes almost parallel (within 1e-6 rad) that the rails size differently across and along (stretch)); |
| 4 | centerline?: \{sketch, curves: \[ids in order\]\} (one chain of lines and arcs meeting tangent, crossing or ending on the plane of every section, in the sections' order; it need not pass through the profiles: the loft follows it like a sweep along its path, the sections between staying square to it while they blend from one profile to the next; not with rails, an apex or sections that have holes); |
| 5 | connectors?: \[\[\{curve: id, at: 0…1\}, …\]\] (at most 64, each one point on every section in order, on a curve of that section's sketch at the fraction of the curve's own parameter: the walls join these points; the vertices between pair as without them; not on sections with holes, an apex or a centerline); |
| 6 | leave?: \[null \| \{angle?: degrees within 85 either way (default 0, positive turns outwards), strength?: above 0 and below 3 (default 1)\}, same for the last section\] (how the loft leaves its first section and arrives at its last against the loft without it; not with rails, an apex or a centerline); |
| 7 | continuity?: \[g0\|g1\|g2\|g3, g0\|g1\|g2\|g3\] (each end, default g0: how smoothly the loft meets the straight extrusion of its first and last section, square to the section's plane, such as the walls of a body extruded from it — g0 only passes through the section, g1 tangent, g2 curvature, g3 the change of curvature; not with rails, an apex, a centerline, connectors or an end angle or strength); |
| 8 | operation?: new\|join\|cut\|intersect\|new\_component (new\_component: the new body in a new component under the active one, which stays active; the feature belongs to that component), component\_name?: string (with new\_component: the component's name; default Component1, Component2…), new\_component?: bool (true: as operation new\_component; false, in timeline.redefine: take the feature out of the component it started), touching?, keep\_removed?: bool (as solid.extrude's), targets? (Join excludes hidden bodies from automatic targets; explicit targets or participants may include them), name?, body\_name? |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
sections: [{sketch, profiles?} | {sketch, point: id, tip?: pointed|tangent} (the loft closes at the sketch point: pointed, the default, in an apex; tangent in a dome that reaches the point tangent to the plane through it parallel to the profile's sketch plane, not with rails) | {face: [x,y,z], body?} (a planar face of a body: its outline, which follows the face)] (2…50, in order; matching hole counts, no holes at an apex); rails?: [{sketch, curves: [ids in order]}] (1…16 guide rails from the first section to the last, through every section's outline: the loft follows them between the sections, passing through every rail; not with sections that have holes; to an apex too); rail_fit?: scale|stretch (one or two rails; with three or more it has no effect: each section is warped between them to pass through them all; default scale: with one rail the sections grow evenly with the rail's distance from their middle, with two with the distance between the rails; stretch: only that way. A side whose edge lies in one plane in every section (within 1e-9 of the loft's size; a half body's face on its symmetry plane, a flat bottom) stays in that plane when one of one or two rails lies in it (planes in at most two directions): the sections are sized along and across the plane instead of turned: with one rail as rail_fit says (scale: the rail's size both ways; stretch: each way its share of the stretch toward the rail), with two rails each way by their distance that way, and rail_fit only decides a way the two rails do not set; where that sizing cannot keep every such plane and follow the rails the sections turn as described: a rail crossing a kept plane, two rails almost level (under 1/1000 of their distance) along a way they move apart, or two kept planes almost parallel (within 1e-6 rad) that the rails size differently across and along (stretch)); centerline?: {sketch, curves: [ids in order]} (one chain of lines and arcs meeting tangent, crossing or ending on the plane of every section, in the sections' order; it need not pass through the profiles: the loft follows it like a sweep along its path, the sections between staying square to it while they blend from one profile to the next; not with rails, an apex or sections that have holes); connectors?: [[{curve: id, at: 0…1}, …]] (at most 64, each one point on every section in order, on a curve of that section's sketch at the fraction of the curve's own parameter: the walls join these points; the vertices between pair as without them; not on sections with holes, an apex or a centerline); leave?: [null | {angle?: degrees within 85 either way (default 0, positive turns outwards), strength?: above 0 and below 3 (default 1)}, same for the last section] (how the loft leaves its first section and arrives at its last against the loft without it; not with rails, an apex or a centerline); continuity?: [g0|g1|g2|g3, g0|g1|g2|g3] (each end, default g0: how smoothly the loft meets the straight extrusion of its first and last section, square to the section's plane, such as the walls of a body extruded from it — g0 only passes through the section, g1 tangent, g2 curvature, g3 the change of curvature; not with rails, an apex, a centerline, connectors or an end angle or strength); operation?: new|join|cut|intersect|new_component (new_component: the new body in a new component under the active one, which stays active; the feature belongs to that component), component_name?: string (with new_component: the component's name; default Component1, Component2…), new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started), touching?, keep_removed?: bool (as solid.extrude's), targets? (Join excludes hidden bodies from automatic targets; explicit targets or participants may include them), name?, body_name?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "loft",
  "id": "solid.loft",
  "label": "Loft",
  "panel": "CREATE",
  "params": "sections: [{sketch, profiles?} | {sketch, point: id, tip?: pointed|tangent} (the loft closes at the sketch point: pointed, the default, in an apex; tangent in a dome that reaches the point tangent to the plane through it parallel to the profile's sketch plane, not with rails) | {face: [x,y,z], body?} (a planar face of a body: its outline, which follows the face)] (2…50, in order; matching hole counts, no holes at an apex); rails?: [{sketch, curves: [ids in order]}] (1…16 guide rails from the first section to the last, through every section's outline: the loft follows them between the sections, passing through every rail; not with sections that have holes; to an apex too); rail_fit?: scale|stretch (one or two rails; with three or more it has no effect: each section is warped between them to pass through them all; default scale: with one rail the sections grow evenly with the rail's distance from their middle, with two with the distance between the rails; stretch: only that way. A side whose edge lies in one plane in every section (within 1e-9 of the loft's size; a half body's face on its symmetry plane, a flat bottom) stays in that plane when one of one or two rails lies in it (planes in at most two directions): the sections are sized along and across the plane instead of turned: with one rail as rail_fit says (scale: the rail's size both ways; stretch: each way its share of the stretch toward the rail), with two rails each way by their distance that way, and rail_fit only decides a way the two rails do not set; where that sizing cannot keep every such plane and follow the rails the sections turn as described: a rail crossing a kept plane, two rails almost level (under 1/1000 of their distance) along a way they move apart, or two kept planes almost parallel (within 1e-6 rad) that the rails size differently across and along (stretch)); centerline?: {sketch, curves: [ids in order]} (one chain of lines and arcs meeting tangent, crossing or ending on the plane of every section, in the sections' order; it need not pass through the profiles: the loft follows it like a sweep along its path, the sections between staying square to it while they blend from one profile to the next; not with rails, an apex or sections that have holes); connectors?: [[{curve: id, at: 0…1}, …]] (at most 64, each one point on every section in order, on a curve of that section's sketch at the fraction of the curve's own parameter: the walls join these points; the vertices between pair as without them; not on sections with holes, an apex or a centerline); leave?: [null | {angle?: degrees within 85 either way (default 0, positive turns outwards), strength?: above 0 and below 3 (default 1)}, same for the last section] (how the loft leaves its first section and arrives at its last against the loft without it; not with rails, an apex or a centerline); continuity?: [g0|g1|g2|g3, g0|g1|g2|g3] (each end, default g0: how smoothly the loft meets the straight extrusion of its first and last section, square to the section's plane, such as the walls of a body extruded from it — g0 only passes through the section, g1 tangent, g2 curvature, g3 the change of curvature; not with rails, an apex, a centerline, connectors or an end angle or strength); operation?: new|join|cut|intersect|new_component (new_component: the new body in a new component under the active one, which stays active; the feature belongs to that component), component_name?: string (with new_component: the component's name; default Component1, Component2…), new_component?: bool (true: as operation new_component; false, in timeline.redefine: take the feature out of the component it started), touching?, keep_removed?: bool (as solid.extrude's), targets? (Join excludes hidden bodies from automatic targets; explicit targets or participants may include them), name?, body_name?",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | metadata changed | unchanged |
| [0.57.0](../../0.57.0/commands/solid.loft.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/solid.loft.md) | metadata changed | unchanged |
| [0.54.1](../../0.54.1/commands/solid.loft.md) | metadata changed | unchanged |
| [0.53.0](../../0.53.0/commands/solid.loft.md) | metadata changed | unchanged |
| [0.52.0](../../0.52.0/commands/solid.loft.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/solid.loft.md) | metadata changed | unchanged |
| [0.49.0](../../0.49.0/commands/solid.loft.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.loft.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/solid.loft.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/solid.loft.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/solid.loft.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
