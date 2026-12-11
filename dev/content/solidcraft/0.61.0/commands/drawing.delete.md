{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "drawing.delete",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/drawing.delete.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/drawing.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/drawing.delete.json)

Delete Drawing

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (4779e45a)](https://github.com/tangency-labs/solidcraft/tree/4779e45a4dc7e81bded1b43a708281fc55cd3988)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | drawing: id or name (one only one drawing has) → deleted: its id; closed when it was open (one undo step of the model) |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
drawing: id or name (one only one drawing has) → deleted: its id; closed when it was open (one undo step of the model)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "delete",
  "id": "drawing.delete",
  "label": "Delete Drawing",
  "panel": "",
  "params": "drawing: id or name (one only one drawing has) → deleted: its id; closed when it was open (one undo step of the model)",
  "shortcut": null,
  "state": {
    "checked": null,
    "pressed": false
  },
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/drawing.delete.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.delete.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.delete.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.delete.md) | metadata changed | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.delete.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/drawing.delete.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
