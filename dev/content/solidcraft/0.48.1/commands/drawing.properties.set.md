{
  "referenceBackend": "solidcraft",
  "referenceCategory": "drawing",
  "referenceKind": "command",
  "referenceVersion": "0.48.1",
  "title": "drawing.properties.set",
  "type": "reference",
  "url": "/solidcraft/0.48.1/commands/drawing.properties.set.html"
}

[Registry JSON](../../../../solidcraft/0.48.1/commands/drawing.properties.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.48.1/describe/drawing.properties.set.json)

Change Drawing Properties

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (e5bc9288)](https://github.com/tangency-labs/solidcraft/tree/e5bc9288aab2f6f1d8661afc6d9702d75a6e171e)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | key and value, or values: \{key: value, …\} (all or nothing, one undo step), as document.metadata.set takes them → metadata, changed: \[keys\] |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
key and value, or values: {key: value, …} (all or nothing, one undo step), as document.metadata.set takes them → metadata, changed: [keys]
```

```json
{
  "disabled_reason": "open a drawing first (drawing.open, or drawing.create)",
  "enabled": false,
  "icon": "settings",
  "id": "drawing.properties.set",
  "label": "Change Drawing Properties",
  "panel": "",
  "params": "key and value, or values: {key: value, …} (all or nothing, one undo step), as document.metadata.set takes them → metadata, changed: [keys]",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/drawing.properties.set.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/drawing.properties.set.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/drawing.properties.set.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/drawing.properties.set.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/drawing.properties.set.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/drawing.properties.set.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/drawing.properties.set.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/drawing.properties.set.md) | unchanged | unchanged |
| 0.48.1 (current) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/drawing.properties.set.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
