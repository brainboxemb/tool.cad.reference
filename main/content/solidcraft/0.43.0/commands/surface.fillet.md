{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "surface.fillet",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/surface.fillet.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/surface.fillet.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/surface.fillet.json)

Surface Fillet

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (8ba46e9e)](https://github.com/tangency-labs/solidcraft/tree/8ba46e9e2181396a9b5903b98031399aef61cf26)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | planned: a, b: \{body, point\} (two faces of separate bodies that meet or cross; the points pick the side the ball rolls on); |
| 2 | radius: expr; |
| 3 | trim?: both\|first\|none |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
planned: a, b: {body, point} (two faces of separate bodies that meet or cross; the points pick the side the ball rolls on); radius: expr; trim?: both|first|none
```

```json
{
  "disabled_reason": "not supported yet (issue #769)",
  "enabled": false,
  "icon": "surface_fillet",
  "id": "surface.fillet",
  "label": "Surface Fillet",
  "panel": "MODIFY",
  "params": "planned: a, b: {body, point} (two faces of separate bodies that meet or cross; the points pick the side the ball rolls on); radius: expr; trim?: both|first|none",
  "planned": "769",
  "shortcut": null,
  "tab": "SURFACE"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/surface.fillet.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/surface.fillet.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/surface.fillet.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/surface.fillet.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/surface.fillet.md) | metadata changed | input: modified |
| [0.52.0](../../0.52.0/commands/surface.fillet.md) | metadata changed | input: introduced, output: introduced |
| [0.50.0](../../0.50.0/commands/surface.fillet.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/surface.fillet.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/surface.fillet.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/surface.fillet.md) | unchanged | unchanged |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/surface.fillet.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
