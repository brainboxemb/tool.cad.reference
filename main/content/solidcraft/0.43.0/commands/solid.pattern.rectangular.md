{
  "referenceBackend": "solidcraft",
  "referenceCategory": "solid",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "solid.pattern.rectangular",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/solid.pattern.rectangular.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/solid.pattern.rectangular.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/solid.pattern.rectangular.json)

Rectangular Pattern

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
features: [names] | bodies: [names] | components: [names]; dir1: [x,y,z]; count1; spacing1; dir2?, count2?, spacing2?; alignment?, alignment2?: left|center|right (default right; counts include the original); reversed?, reversed2?: bool (Flip)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "pattern_rect",
  "id": "solid.pattern.rectangular",
  "label": "Rectangular Pattern",
  "panel": "CREATE",
  "params": "features: [names] | bodies: [names] | components: [names]; dir1: [x,y,z]; count1; spacing1; dir2?, count2?, spacing2?; alignment?, alignment2?: left|center|right (default right; counts include the original); reversed?, reversed2?: bool (Flip)",
  "shortcut": null,
  "tab": "SOLID"
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.54.1](../../0.54.1/commands/solid.pattern.rectangular.md) | metadata changed | input: modified, output: modified |
| [0.53.0](../../0.53.0/commands/solid.pattern.rectangular.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/solid.pattern.rectangular.md) | metadata changed | input: modified |
| [0.50.0](../../0.50.0/commands/solid.pattern.rectangular.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/solid.pattern.rectangular.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/solid.pattern.rectangular.md) | metadata changed | input: modified, output: modified |
| [0.45.0](../../0.45.0/commands/solid.pattern.rectangular.md) | unchanged | input: introduced, output: introduced |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/solid.pattern.rectangular.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
