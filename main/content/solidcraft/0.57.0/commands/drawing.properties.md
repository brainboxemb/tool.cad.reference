{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "drawing.properties",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/drawing.properties.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/drawing.properties.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/drawing.properties.json)

Drawing Properties

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (7e2995b7)](https://github.com/tangency-labs/solidcraft/tree/7e2995b7b28dc8bde00ff9159c191839a95634f6)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | → metadata: the drawing's properties as saved (other tools' keys too); |
| 2 | properties: project, part\_number, revision, author, organization, description, material, finish and license, each its text or null. The design properties' rules (document.metadata). |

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
| [0.61.0](../../0.61.0/commands/drawing.properties.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.properties.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.properties.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.properties.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.properties.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.properties.md) | metadata changed | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.properties.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/drawing.properties.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/drawing.properties.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
