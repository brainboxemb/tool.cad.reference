{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.52.0",
  "title": "drawing.properties",
  "type": "reference",
  "url": "/solidcraft/0.52.0/commands/drawing.properties.html"
}

[Registry JSON](../../../../solidcraft/0.52.0/commands/drawing.properties.json) · [Exact engine.describe JSON](../../../../solidcraft/0.52.0/describe/drawing.properties.json)

Drawing Properties

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
→ metadata: the drawing's properties as saved (other tools' keys too); properties: project, part_number, revision, author, organization, description, material, finish and license, each its text or null. The design properties' rules (document.metadata).
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "settings",
  "id": "drawing.properties",
  "label": "Drawing Properties",
  "panel": "",
  "params": "→ metadata: the drawing's properties as saved (other tools' keys too); properties: project, part_number, revision, author, organization, description, material, finish and license, each its text or null. The design properties' rules (document.metadata).",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.54.1](../../0.54.1/commands/drawing.properties.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.properties.md) | unchanged | unchanged |
| 0.52.0 (current) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.properties.md) | metadata changed | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.properties.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.properties.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/drawing.properties.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
