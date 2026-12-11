{
  "referenceBackend": "solidcraft",
  "referenceCategory": "view",
  "referenceKind": "command",
  "referenceVersion": "0.45.0",
  "title": "view.render_stage",
  "type": "reference",
  "url": "/solidcraft/0.45.0/commands/view.render_stage.html"
}

[Registry JSON](../../../../solidcraft/0.45.0/commands/view.render_stage.json) · [Exact engine.describe JSON](../../../../solidcraft/0.45.0/describe/view.render_stage.json)

Render Stage

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (e8ce12ef)](https://github.com/tangency-labs/solidcraft/tree/e8ce12ef78fe76281a04b7242a9ce059ff7d5067)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | stage: look\|light\|frame\|output → \{stage\}; per-document UI state, never edits or evaluates the design; headless validation only |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
stage: look|light|frame|output → {stage}; per-document UI state, never edits or evaluates the design; headless validation only
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "render_scene",
  "id": "view.render_stage",
  "label": "Render Stage",
  "panel": "",
  "params": "stage: look|light|frame|output → {stage}; per-document UI state, never edits or evaluates the design; headless validation only",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/view.render_stage.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/view.render_stage.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/view.render_stage.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/view.render_stage.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/view.render_stage.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/view.render_stage.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/view.render_stage.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/view.render_stage.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/view.render_stage.md) | unchanged | input: introduced, output: introduced |
| 0.45.0 (current) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/view.render_stage.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/view.render_stage.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
