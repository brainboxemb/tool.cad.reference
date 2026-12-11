{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.54.1",
  "title": "solid.loft",
  "type": "reference",
  "url": "/solidcraft/0.54.1/commands/solid.loft.html"
}

[Registry JSON](../../../../solidcraft/0.54.1/commands/solid.loft.json) · [Exact engine.describe JSON](../../../../solidcraft/0.54.1/describe/solid.loft.json)

Loft

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (c8cf30aa)](https://github.com/tangency-labs/solidcraft/tree/c8cf30aafdb524964e11f46a48bc2ccd4009da0f)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | sections: \[\{sketch, profiles?\} \| \{sketch, point: id, tip?: pointed\|tangent\} (the loft closes at the sketch point: pointed, the default, in an apex; tangent in a dome that reaches the point tangent to the plane through it parallel to the profile's sketch plane, not with rails) \| \{face: \[x,y,z\], body?\} (a planar face of a body: its outline, which follows the face)\] (2…50, in order; matching hole counts, no holes at an apex); |
| 2 | rails?: \[\{sketch, curves: \[ids in order\]\}\] (1…16 guide rails from the first section to the last, through every section's outline: the loft follows them between the sections, passing through every rail; not with sections that have holes; one or two to an apex); |
| 3 | rail\_fit?: scale\|stretch (one or two rails; with three or more it has no effect: each section is warped between them to pass through them all; default scale: with one rail the sections grow evenly with the rail's distance from their middle, with two with the distance between the rails; stretch: only that way); |
| 4 | centerline?: \{sketch, curves: \[ids in order\]\} (one chain of lines and arcs meeting tangent, crossing or ending on the plane of every section, in the sections' order; it need not pass through the profiles: the loft follows it like a sweep along its path, the sections between staying square to it while they blend from one profile to the next; not with rails, an apex or sections that have holes); |
| 5 | operation?, touching?, targets? (Join excludes hidden bodies from automatic targets; explicit targets or participants may include them), name?, body\_name? |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
sections: [{sketch, profiles?} | {sketch, point: id, tip?: pointed|tangent} (the loft closes at the sketch point: pointed, the default, in an apex; tangent in a dome that reaches the point tangent to the plane through it parallel to the profile's sketch plane, not with rails) | {face: [x,y,z], body?} (a planar face of a body: its outline, which follows the face)] (2…50, in order; matching hole counts, no holes at an apex); rails?: [{sketch, curves: [ids in order]}] (1…16 guide rails from the first section to the last, through every section's outline: the loft follows them between the sections, passing through every rail; not with sections that have holes; one or two to an apex); rail_fit?: scale|stretch (one or two rails; with three or more it has no effect: each section is warped between them to pass through them all; default scale: with one rail the sections grow evenly with the rail's distance from their middle, with two with the distance between the rails; stretch: only that way); centerline?: {sketch, curves: [ids in order]} (one chain of lines and arcs meeting tangent, crossing or ending on the plane of every section, in the sections' order; it need not pass through the profiles: the loft follows it like a sweep along its path, the sections between staying square to it while they blend from one profile to the next; not with rails, an apex or sections that have holes); operation?, touching?, targets? (Join excludes hidden bodies from automatic targets; explicit targets or participants may include them), name?, body_name?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "loft",
  "id": "solid.loft",
  "label": "Loft",
  "panel": "CREATE",
  "params": "sections: [{sketch, profiles?} | {sketch, point: id, tip?: pointed|tangent} (the loft closes at the sketch point: pointed, the default, in an apex; tangent in a dome that reaches the point tangent to the plane through it parallel to the profile's sketch plane, not with rails) | {face: [x,y,z], body?} (a planar face of a body: its outline, which follows the face)] (2…50, in order; matching hole counts, no holes at an apex); rails?: [{sketch, curves: [ids in order]}] (1…16 guide rails from the first section to the last, through every section's outline: the loft follows them between the sections, passing through every rail; not with sections that have holes; one or two to an apex); rail_fit?: scale|stretch (one or two rails; with three or more it has no effect: each section is warped between them to pass through them all; default scale: with one rail the sections grow evenly with the rail's distance from their middle, with two with the distance between the rails; stretch: only that way); centerline?: {sketch, curves: [ids in order]} (one chain of lines and arcs meeting tangent, crossing or ending on the plane of every section, in the sections' order; it need not pass through the profiles: the loft follows it like a sweep along its path, the sections between staying square to it while they blend from one profile to the next; not with rails, an apex or sections that have holes); operation?, touching?, targets? (Join excludes hidden bodies from automatic targets; explicit targets or participants may include them), name?, body_name?",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/solid.loft.md) | metadata changed | unchanged |
| [0.57.0](../../0.57.0/commands/solid.loft.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/solid.loft.md) | metadata changed | unchanged |
| 0.54.1 (current) | metadata changed | unchanged |
| [0.53.0](../../0.53.0/commands/solid.loft.md) | metadata changed | unchanged |
| [0.52.0](../../0.52.0/commands/solid.loft.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/solid.loft.md) | metadata changed | unchanged |
| [0.49.0](../../0.49.0/commands/solid.loft.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.loft.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/solid.loft.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/solid.loft.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/solid.loft.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
