{
  "referenceBackend": "solidcraft",
  "referenceCategory": "surface",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "surface.revolve",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/surface.revolve.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/surface.revolve.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/surface.revolve.json)

Surface Revolve

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (8ba46e9e)](https://github.com/tangency-labs/solidcraft/tree/8ba46e9e2181396a9b5903b98031399aef61cf26)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | sketch?: id\|name; |
| 2 | curves?: \[curve ids\] and/or profiles? (as surface.extrude); |
| 3 | axis: sketch line id\|x\|y\|X\|Y\|Z\|\{type: world, axis: X\|Y\|Z\}\|\{sketch, curve\} (a line of another sketch, followed in that sketch)\|construction axis name\|\{origin, dir\} (origin: numbers or length expressions, followed when parameters change) \| \{edge\|face: \[x,y,z\]\} (a straight or circular edge, or a cylinder, cone or torus face: about its axis, followed as the model changes); |
| 4 | angle?: expr (default 360 deg); |
| 5 | angle2?: expr (the other side); |
| 6 | symmetric?: bool; |
| 7 | name?, body\_name? (a surface body, no caps; a solid where a full turn closes it) |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
sketch?: id|name; curves?: [curve ids] and/or profiles? (as surface.extrude); axis: sketch line id|x|y|X|Y|Z|{type: world, axis: X|Y|Z}|{sketch, curve} (a line of another sketch, followed in that sketch)|construction axis name|{origin, dir} (origin: numbers or length expressions, followed when parameters change) | {edge|face: [x,y,z]} (a straight or circular edge, or a cylinder, cone or torus face: about its axis, followed as the model changes); angle?: expr (default 360 deg); angle2?: expr (the other side); symmetric?: bool; name?, body_name? (a surface body, no caps; a solid where a full turn closes it)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "surface_revolve",
  "id": "surface.revolve",
  "label": "Surface Revolve",
  "panel": "CREATE",
  "params": "sketch?: id|name; curves?: [curve ids] and/or profiles? (as surface.extrude); axis: sketch line id|x|y|X|Y|Z|{type: world, axis: X|Y|Z}|{sketch, curve} (a line of another sketch, followed in that sketch)|construction axis name|{origin, dir} (origin: numbers or length expressions, followed when parameters change) | {edge|face: [x,y,z]} (a straight or circular edge, or a cylinder, cone or torus face: about its axis, followed as the model changes); angle?: expr (default 360 deg); angle2?: expr (the other side); symmetric?: bool; name?, body_name? (a surface body, no caps; a solid where a full turn closes it)",
  "shortcut": null,
  "tab": "SURFACE"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/surface.revolve.md) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/surface.revolve.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/surface.revolve.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/surface.revolve.md) | unchanged | input: modified |
| [0.53.0](../../0.53.0/commands/surface.revolve.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/surface.revolve.md) | unchanged | input: modified |
| [0.50.0](../../0.50.0/commands/surface.revolve.md) | metadata changed | input: modified |
| [0.49.0](../../0.49.0/commands/surface.revolve.md) | metadata changed | input: modified |
| [0.48.1](../../0.48.1/commands/surface.revolve.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/surface.revolve.md) | unchanged | input: introduced, output: introduced |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/surface.revolve.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
