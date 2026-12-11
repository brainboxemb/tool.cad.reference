{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.54.1",
  "title": "drawing.open",
  "type": "reference",
  "url": "/solidcraft/0.54.1/commands/drawing.open.html"
}

[Registry JSON](../../../../solidcraft/0.54.1/commands/drawing.open.json) · [Exact engine.describe JSON](../../../../solidcraft/0.54.1/describe/drawing.open.json)

Open Drawing

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (c8cf30aa)](https://github.com/tangency-labs/solidcraft/tree/c8cf30aafdb524964e11f46a48bc2ccd4009da0f)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | drawing: id (from drawing.list) or name (one only one drawing has) → as drawing.inspect. The drawing commands then change it; the model's wait until drawing.close |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
drawing: id (from drawing.list) or name (one only one drawing has) → as drawing.inspect. The drawing commands then change it; the model's wait until drawing.close
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "open",
  "id": "drawing.open",
  "label": "Open Drawing",
  "panel": "",
  "params": "drawing: id (from drawing.list) or name (one only one drawing has) → as drawing.inspect. The drawing commands then change it; the model's wait until drawing.close",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/drawing.open.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/drawing.open.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.open.md) | unchanged | unchanged |
| 0.54.1 (current) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.open.md) | metadata changed | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.open.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.open.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.open.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.open.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/drawing.open.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
