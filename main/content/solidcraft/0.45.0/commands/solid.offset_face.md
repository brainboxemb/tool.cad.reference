{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "solid.offset_face",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/solid.offset_face.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/solid.offset_face.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/solid.offset_face.json)

Offset Face

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (e8ce12ef)](https://github.com/tangency-labs/solidcraft/tree/e8ce12ef78fe76281a04b7242a9ce059ff7d5067)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | faces: \[\[x,y,z\] points on faces (planar or curved), or face names from model.faces\]; |
| 2 | distance: expr (positive: outward); |
| 3 | body? |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
faces: [[x,y,z] points on faces (planar or curved), or face names from model.faces]; distance: expr (positive: outward); body?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "offset_face",
  "id": "solid.offset_face",
  "label": "Offset Face",
  "panel": "MODIFY",
  "params": "faces: [[x,y,z] points on faces (planar or curved), or face names from model.faces]; distance: expr (positive: outward); body?",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/solid.offset_face.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/solid.offset_face.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/solid.offset_face.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/solid.offset_face.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/solid.offset_face.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/solid.offset_face.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/solid.offset_face.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/solid.offset_face.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.offset_face.md) | unchanged | input: introduced, output: introduced |
| 0.45.0 (current) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/solid.offset_face.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/solid.offset_face.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
