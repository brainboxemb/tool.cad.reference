{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "solid.loft",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/solid.loft.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/solid.loft.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/solid.loft.json)

Loft

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (e8ce12ef)](https://github.com/tangency-labs/solidcraft/tree/e8ce12ef78fe76281a04b7242a9ce059ff7d5067)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | sections: \[\{sketch, profiles?\} \| \{sketch, point: id\} (an apex)\] (2…50, in order; matching hole counts, no holes at an apex); |
| 2 | rails?: \[\{sketch, curves: \[ids in order\]\}\] (one or two guide rails from the first section to the last, through every section's outline: the loft follows them between the sections; not with sections that have holes); |
| 3 | rail\_fit?: scale\|stretch (default scale: with one rail the sections grow evenly with the rail's distance from their middle, with two with the distance between the rails; stretch: only that way); |
| 4 | operation?, touching?, targets? (Join excludes hidden bodies from automatic targets; explicit targets or participants may include them), name?, body\_name? |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
sections: [{sketch, profiles?} | {sketch, point: id} (an apex)] (2…50, in order; matching hole counts, no holes at an apex); rails?: [{sketch, curves: [ids in order]}] (one or two guide rails from the first section to the last, through every section's outline: the loft follows them between the sections; not with sections that have holes); rail_fit?: scale|stretch (default scale: with one rail the sections grow evenly with the rail's distance from their middle, with two with the distance between the rails; stretch: only that way); operation?, touching?, targets? (Join excludes hidden bodies from automatic targets; explicit targets or participants may include them), name?, body_name?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "loft",
  "id": "solid.loft",
  "label": "Loft",
  "panel": "CREATE",
  "params": "sections: [{sketch, profiles?} | {sketch, point: id} (an apex)] (2…50, in order; matching hole counts, no holes at an apex); rails?: [{sketch, curves: [ids in order]}] (one or two guide rails from the first section to the last, through every section's outline: the loft follows them between the sections; not with sections that have holes); rail_fit?: scale|stretch (default scale: with one rail the sections grow evenly with the rail's distance from their middle, with two with the distance between the rails; stretch: only that way); operation?, touching?, targets? (Join excludes hidden bodies from automatic targets; explicit targets or participants may include them), name?, body_name?",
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
| [0.54.1](../../0.54.1/commands/solid.loft.md) | metadata changed | unchanged |
| [0.53.0](../../0.53.0/commands/solid.loft.md) | metadata changed | unchanged |
| [0.52.0](../../0.52.0/commands/solid.loft.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/solid.loft.md) | metadata changed | unchanged |
| [0.49.0](../../0.49.0/commands/solid.loft.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.loft.md) | unchanged | unchanged |
| 0.45.0 (current) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/solid.loft.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/solid.loft.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
