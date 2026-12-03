{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.42.0",
  "title": "solid.pattern.path",
  "type": "reference",
  "url": "/solidcraft/0.42.0/commands/solid.pattern.path.html"
}

[Registry JSON](../../../../solidcraft/0.42.0/commands/solid.pattern.path.json) · [Exact engine.describe JSON](../../../../solidcraft/0.42.0/describe/solid.pattern.path.json)

Pattern on Path

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
features: [names] | bodies: [names]; path_sketch: sketch; path: [curve ids in order]; count; spacing (between instances) | distance (first to last); orientation?: identical|path; flip?: bool
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "pattern_path",
  "id": "solid.pattern.path",
  "label": "Pattern on Path",
  "panel": "CREATE",
  "params": "features: [names] | bodies: [names]; path_sketch: sketch; path: [curve ids in order]; count; spacing (between instances) | distance (first to last); orientation?: identical|path; flip?: bool",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.54.1](../../0.54.1/commands/solid.pattern.path.md) | metadata changed | input: modified, output: modified |
| [0.53.0](../../0.53.0/commands/solid.pattern.path.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/solid.pattern.path.md) | metadata changed | input: modified |
| [0.50.0](../../0.50.0/commands/solid.pattern.path.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/solid.pattern.path.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.pattern.path.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/solid.pattern.path.md) | unchanged | input: introduced, output: introduced |
| [0.43.0](../../0.43.0/commands/solid.pattern.path.md) | unchanged | unchanged |
| 0.42.0 (current) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
