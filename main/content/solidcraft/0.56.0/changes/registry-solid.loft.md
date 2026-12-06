{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.56.0",
  "title": "solid.loft — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.56.0/changes/registry-solid.loft.html"
}

**Changed** · 0.54.1 → 0.56.0

[Back to version changes](../changes.md)

[Previous command](../../0.54.1/commands/solid.loft.md)

[Current command](../commands/solid.loft.md)

## Registry fields

| Field or JSON Pointer | 0.54.1 | 0.56.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.54.1**

```json
"sections: [{sketch, profiles?} | {sketch, point: id, tip?: pointed|tangent} (the loft closes at the sketch point: pointed, the default, in an apex; tangent in a dome that reaches the point tangent to the plane through it parallel to the profile's sketch plane, not with rails) | {face: [x,y,z], body?} (a planar face of a body: its outline, which follows the face)] (2…50, in order; matching hole counts, no holes at an apex); rails?: [{sketch, curves: [ids in order]}] (1…16 guide rails from the first section to the last, through every section's outline: the loft follows them between the sections, passing through every rail; not with sections that have holes; one or two to an apex); rail_fit?: scale|stretch (one or two rails; with three or more it has no effect: each section is warped between them to pass through them all; default scale: with one rail the sections grow evenly with the rail's distance from their middle, with two with the distance between the rails; stretch: only that way); centerline?: {sketch, curves: [ids in order]} (one chain of lines and arcs meeting tangent, crossing or ending on the plane of every section, in the sections' order; it need not pass through the profiles: the loft follows it like a sweep along its path, the sections between staying square to it while they blend from one profile to the next; not with rails, an apex or sections that have holes); operation?, touching?, targets? (Join excludes hidden bodies from automatic targets; explicit targets or participants may include them), name?, body_name?"
```

**0.56.0**

```json
"sections: [{sketch, profiles?} | {sketch, point: id, tip?: pointed|tangent} (the loft closes at the sketch point: pointed, the default, in an apex; tangent in a dome that reaches the point tangent to the plane through it parallel to the profile's sketch plane, not with rails) | {face: [x,y,z], body?} (a planar face of a body: its outline, which follows the face)] (2…50, in order; matching hole counts, no holes at an apex); rails?: [{sketch, curves: [ids in order]}] (1…16 guide rails from the first section to the last, through every section's outline: the loft follows them between the sections, passing through every rail; not with sections that have holes; one or two to an apex); rail_fit?: scale|stretch (one or two rails; with three or more it has no effect: each section is warped between them to pass through them all; default scale: with one rail the sections grow evenly with the rail's distance from their middle, with two with the distance between the rails; stretch: only that way); centerline?: {sketch, curves: [ids in order]} (one chain of lines and arcs meeting tangent, crossing or ending on the plane of every section, in the sections' order; it need not pass through the profiles: the loft follows it like a sweep along its path, the sections between staying square to it while they blend from one profile to the next; not with rails, an apex or sections that have holes); connectors?: [[{curve: id, at: 0…1}, …]] (at most 64, each one point on every section in order, on a curve of that section's sketch at the fraction of the curve's own parameter: the walls join these points; the vertices between pair as without them; not on sections with holes, an apex or a centerline); leave?: [null | {angle?: degrees within 85 either way (default 0, positive turns outwards), strength?: above 0 and below 3 (default 1)}, same for the last section] (how the loft leaves its first section and arrives at its last against the loft without it; not with rails, an apex or a centerline); operation?, touching?, targets? (Join excludes hidden bodies from automatic targets; explicit targets or participants may include them), name?, body_name?"
```

Native metadata comparison only; runtime compatibility is not verified.
