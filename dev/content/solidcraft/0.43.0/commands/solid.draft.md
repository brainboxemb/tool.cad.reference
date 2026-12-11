{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "solid.draft",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/solid.draft.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/solid.draft.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/solid.draft.json)

Draft

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (8ba46e9e)](https://github.com/tangency-labs/solidcraft/tree/8ba46e9e2181396a9b5903b98031399aef61cf26)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | faces: \[\[x,y,z\] points, or face names from model.faces\]; |
| 2 | angle: expr; |
| 3 | neutral: XY\|XZ\|YZ\|plane name\|\{origin, normal\}; |
| 4 | pull?: \[x,y,z\] (default: neutral plane normal); |
| 5 | body? |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
faces: [[x,y,z] points, or face names from model.faces]; angle: expr; neutral: XY|XZ|YZ|plane name|{origin, normal}; pull?: [x,y,z] (default: neutral plane normal); body?
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "draft",
  "id": "solid.draft",
  "label": "Draft",
  "panel": "MODIFY",
  "params": "faces: [[x,y,z] points, or face names from model.faces]; angle: expr; neutral: XY|XZ|YZ|plane name|{origin, normal}; pull?: [x,y,z] (default: neutral plane normal); body?",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/solid.draft.md) | unchanged | output: modified |
| [0.57.0](../../0.57.0/commands/solid.draft.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/solid.draft.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/solid.draft.md) | unchanged | input: modified |
| [0.53.0](../../0.53.0/commands/solid.draft.md) | unchanged | input: modified |
| [0.52.0](../../0.52.0/commands/solid.draft.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/solid.draft.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/solid.draft.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.draft.md) | unchanged | input: introduced, output: introduced |
| [0.45.0](../../0.45.0/commands/solid.draft.md) | unchanged | unchanged |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/solid.draft.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
