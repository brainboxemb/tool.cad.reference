{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.53.0",
  "title": "drawing.delete",
  "type": "reference",
  "url": "/solidcraft/0.53.0/commands/drawing.delete.html"
}

[Registry JSON](../../../../solidcraft/0.53.0/commands/drawing.delete.json) · [Exact engine.describe JSON](../../../../solidcraft/0.53.0/describe/drawing.delete.json)

Delete Drawing

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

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
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.54.1](../../0.54.1/commands/drawing.delete.md) | unchanged | unchanged |
| 0.53.0 (current) | metadata changed | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.delete.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.delete.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.delete.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.delete.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/drawing.delete.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
