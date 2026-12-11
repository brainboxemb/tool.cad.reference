{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "solid.mirror",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/solid.mirror.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/solid.mirror.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/solid.mirror.json)

Mirror

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (8ba46e9e)](https://github.com/tangency-labs/solidcraft/tree/8ba46e9e2181396a9b5903b98031399aef61cf26)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | features: \[names\] \| bodies: \[names\] (combine?: join with the original); |
| 2 | plane: XY\|XZ\|YZ\|construction plane name or id\|\{origin, normal\}\|\{origin, x\_dir, y\_dir\} (origin coordinates may be length expressions; the mirror follows them, or a construction plane) |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
features: [names] | bodies: [names] (combine?: join with the original); plane: XY|XZ|YZ|construction plane name or id|{origin, normal}|{origin, x_dir, y_dir} (origin coordinates may be length expressions; the mirror follows them, or a construction plane)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "mirror",
  "id": "solid.mirror",
  "label": "Mirror",
  "panel": "CREATE",
  "params": "features: [names] | bodies: [names] (combine?: join with the original); plane: XY|XZ|YZ|construction plane name or id|{origin, normal}|{origin, x_dir, y_dir} (origin coordinates may be length expressions; the mirror follows them, or a construction plane)",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/solid.mirror.md) | metadata changed | input: modified, output: modified |
| [0.57.0](../../0.57.0/commands/solid.mirror.md) | metadata changed | output: modified |
| [0.56.0](../../0.56.0/commands/solid.mirror.md) | unchanged | output: modified |
| [0.54.1](../../0.54.1/commands/solid.mirror.md) | metadata changed | input: modified |
| [0.53.0](../../0.53.0/commands/solid.mirror.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/solid.mirror.md) | metadata changed | input: modified |
| [0.50.0](../../0.50.0/commands/solid.mirror.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/solid.mirror.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.mirror.md) | unchanged | output: modified |
| [0.45.0](../../0.45.0/commands/solid.mirror.md) | unchanged | input: introduced, output: introduced |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/solid.mirror.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
