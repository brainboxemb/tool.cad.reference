{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "solid.offset_face",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/solid.offset_face.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/solid.offset_face.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/solid.offset_face.json)

Offset Face

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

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
| [0.54.1](../../0.54.1/commands/solid.offset_face.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/solid.offset_face.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/solid.offset_face.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/solid.offset_face.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/solid.offset_face.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.offset_face.md) | unchanged | input: introduced, output: introduced |
| [0.45.0](../../0.45.0/commands/solid.offset_face.md) | unchanged | unchanged |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/solid.offset_face.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
