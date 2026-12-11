{
  "referenceBackend": "solidcraft",
  "referenceCategory": "face",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "face.delete",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/face.delete.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/face.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/face.delete.json)

Delete Face

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (e8ce12ef)](https://github.com/tangency-labs/solidcraft/tree/e8ce12ef78fe76281a04b7242a9ce059ff7d5067)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | faces: \[\[x,y,z\] points on the faces, or face names from model.faces\]; |
| 2 | body?; |
| 3 | heal?: bool (default true: the neighbouring planes close the gap, as when a rounded edge, hole or boss is taken off; false: the gap stays open and the faces left are a surface body) |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
faces: [[x,y,z] points on the faces, or face names from model.faces]; body?; heal?: bool (default true: the neighbouring planes close the gap, as when a rounded edge, hole or boss is taken off; false: the gap stays open and the faces left are a surface body)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete_face",
  "id": "face.delete",
  "label": "Delete Face",
  "panel": "MODIFY",
  "params": "faces: [[x,y,z] points on the faces, or face names from model.faces]; body?; heal?: bool (default true: the neighbouring planes close the gap, as when a rounded edge, hole or boss is taken off; false: the gap stays open and the faces left are a surface body)",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/face.delete.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/face.delete.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/face.delete.md) | unchanged | input: modified, output: modified |
| [0.54.1](../../0.54.1/commands/face.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/face.delete.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/face.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/face.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/face.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/face.delete.md) | metadata changed | input: introduced, output: introduced |
| 0.45.0 (current) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/face.delete.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/face.delete.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
