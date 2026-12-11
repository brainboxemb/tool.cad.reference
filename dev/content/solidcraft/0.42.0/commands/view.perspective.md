{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.42.0",
  "title": "view.perspective",
  "type": "reference",
  "url": "/solidcraft/0.42.0/commands/view.perspective.html"
}

[Registry JSON](../../../../solidcraft/0.42.0/commands/view.perspective.json) · [Exact engine.describe JSON](../../../../solidcraft/0.42.0/describe/view.perspective.json)

Perspective view

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (1b1e940c)](https://github.com/tangency-labs/solidcraft/tree/1b1e940cc48e4d1d5d01971a4be20e2e55647066)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | enabled: bool → enabled; draw the view in perspective, or orthographic when false; a sketch being edited is always shown orthographic |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
enabled: bool → enabled; draw the view in perspective, or orthographic when false; a sketch being edited is always shown orthographic
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "perspective",
  "id": "view.perspective",
  "label": "Perspective view",
  "panel": "",
  "params": "enabled: bool → enabled; draw the view in perspective, or orthographic when false; a sketch being edited is always shown orthographic",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/view.perspective.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/view.perspective.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.perspective.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.perspective.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.perspective.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.perspective.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.perspective.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.perspective.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.perspective.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/view.perspective.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.perspective.md) | unchanged | input: introduced, output: introduced |
| 0.42.0 (current) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
