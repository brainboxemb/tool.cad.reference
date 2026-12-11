{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "surface.extrude",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/surface.extrude.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/surface.extrude.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/surface.extrude.json)

Surface Extrude

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (8ba46e9e)](https://github.com/tangency-labs/solidcraft/tree/8ba46e9e2181396a9b5903b98031399aef61cf26)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | sketch?: id\|name; |
| 2 | curves?: \[curve ids\] (open or closed chains of curves meeting end to end) and/or profiles? (their boundaries; the default when no curves are given); |
| 3 | distance: expr; |
| 4 | direction?: positive\|negative\|symmetric (symmetric: distance is the total, split evenly around the start plane, as solid.extrude); |
| 5 | convention?: total\_distance\|legacy\_per\_side (as solid.extrude; default total\_distance; legacy\_per\_side: the distance on each side, as older symmetric surface extrudes keep); |
| 6 | distance2?: expr; |
| 7 | start\_offset?: expr; |
| 8 | name?, body\_name? (a surface body: walls only, no caps) |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
sketch?: id|name; curves?: [curve ids] (open or closed chains of curves meeting end to end) and/or profiles? (their boundaries; the default when no curves are given); distance: expr; direction?: positive|negative|symmetric (symmetric: distance is the total, split evenly around the start plane, as solid.extrude); convention?: total_distance|legacy_per_side (as solid.extrude; default total_distance; legacy_per_side: the distance on each side, as older symmetric surface extrudes keep); distance2?: expr; start_offset?: expr; name?, body_name? (a surface body: walls only, no caps)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_extrude",
  "id": "surface.extrude",
  "label": "Surface Extrude",
  "panel": "CREATE",
  "params": "sketch?: id|name; curves?: [curve ids] (open or closed chains of curves meeting end to end) and/or profiles? (their boundaries; the default when no curves are given); distance: expr; direction?: positive|negative|symmetric (symmetric: distance is the total, split evenly around the start plane, as solid.extrude); convention?: total_distance|legacy_per_side (as solid.extrude; default total_distance; legacy_per_side: the distance on each side, as older symmetric surface extrudes keep); distance2?: expr; start_offset?: expr; name?, body_name? (a surface body: walls only, no caps)",
  "shortcut": null,
  "tab": "SURFACE"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/surface.extrude.md) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/surface.extrude.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/surface.extrude.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/surface.extrude.md) | unchanged | input: modified |
| [0.53.0](../../0.53.0/commands/surface.extrude.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/surface.extrude.md) | metadata changed | input: modified |
| [0.50.0](../../0.50.0/commands/surface.extrude.md) | metadata changed | input: modified |
| [0.49.0](../../0.49.0/commands/surface.extrude.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/surface.extrude.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/surface.extrude.md) | unchanged | input: introduced, output: introduced |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/surface.extrude.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
