{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "surface.fillet",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/surface.fillet.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/surface.fillet.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/surface.fillet.json)

Surface Fillet

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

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
| [0.54.1](../../0.54.1/commands/surface.fillet.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/surface.fillet.md) | metadata changed | input: modified |
| [0.52.0](../../0.52.0/commands/surface.fillet.md) | metadata changed | input: introduced, output: introduced |
| [0.50.0](../../0.50.0/commands/surface.fillet.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/surface.fillet.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/surface.fillet.md) | unchanged | unchanged |
| 0.45.0 (current) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/surface.fillet.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/surface.fillet.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
