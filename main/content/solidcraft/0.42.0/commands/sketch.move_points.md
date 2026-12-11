{
  "referenceBackend": "solidcraft",
  "referenceCategory": "sketch",
  "referenceKind": "command",
  "referenceVersion": "0.42.0",
  "title": "sketch.move_points",
  "type": "reference",
  "url": "/solidcraft/0.42.0/commands/sketch.move_points.html"
}

[Registry JSON](../../../../solidcraft/0.42.0/commands/sketch.move_points.json) · [Exact engine.describe JSON](../../../../solidcraft/0.42.0/describe/sketch.move_points.json)

Move Sketch Points

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (1b1e940c)](https://github.com/tangency-labs/solidcraft/tree/1b1e940cc48e4d1d5d01971a4be20e2e55647066)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | moves: \[\{point: ref \| near: \[x,y\], to: \[x,y\]\}\] (each point to its own target; \`near\`: the sketch point closest to it, refused when none lies within \`tolerance\` or two are as close), tolerance?: mm (default 0.1); |
| 2 | sketch? → moved: \[\{point, to, at, reached\}\] (\`at\`: where it ended up after the one solve; \`reached\`: whether that is \`to\`); a point placed by parameter expressions is refused, naming them (unfix it with sketch.constraint.fix first) |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
moves: [{point: ref | near: [x,y], to: [x,y]}] (each point to its own target; `near`: the sketch point closest to it, refused when none lies within `tolerance` or two are as close), tolerance?: mm (default 0.1); sketch? → moved: [{point, to, at, reached}] (`at`: where it ended up after the one solve; `reached`: whether that is `to`); a point placed by parameter expressions is refused, naming them (unfix it with sketch.constraint.fix first)
```

```json
{
  "disabled_reason": "no sketch is being edited (Create Sketch or Edit Sketch first)",
  "enabled": false,
  "icon": "sketch_move",
  "id": "sketch.move_points",
  "label": "Move Sketch Points",
  "panel": "",
  "params": "moves: [{point: ref | near: [x,y], to: [x,y]}] (each point to its own target; `near`: the sketch point closest to it, refused when none lies within `tolerance` or two are as close), tolerance?: mm (default 0.1); sketch? → moved: [{point, to, at, reached}] (`at`: where it ended up after the one solve; `reached`: whether that is `to`); a point placed by parameter expressions is refused, naming them (unfix it with sketch.constraint.fix first)",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/sketch.move_points.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/sketch.move_points.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/sketch.move_points.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/sketch.move_points.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/sketch.move_points.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/sketch.move_points.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/sketch.move_points.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/sketch.move_points.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/sketch.move_points.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/sketch.move_points.md) | unchanged | output: modified |
| [0.43.0](../../0.43.0/commands/sketch.move_points.md) | unchanged | input: introduced, output: introduced |
| 0.42.0 (current) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
