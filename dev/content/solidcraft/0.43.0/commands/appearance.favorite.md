{
  "referenceBackend": "solidcraft",
  "referenceCategory": "appearance",
  "referenceKind": "command",
  "referenceVersion": "0.43.0",
  "title": "appearance.favorite",
  "type": "reference",
  "url": "/solidcraft/0.43.0/commands/appearance.favorite.html"
}

[Registry JSON](../../../../solidcraft/0.43.0/commands/appearance.favorite.json) · [Exact engine.describe JSON](../../../../solidcraft/0.43.0/describe/appearance.favorite.json)

Favorite Look

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (8ba46e9e)](https://github.com/tangency-labs/solidcraft/tree/8ba46e9e2181396a9b5903b98031399aef61cf26)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | look: appearance.assign look; |
| 2 | favorite: bool → validated look and preference request; UI library preference only, no document change or dialogs. |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
look: appearance.assign look; favorite: bool → validated look and preference request; UI library preference only, no document change or dialogs.
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "star",
  "id": "appearance.favorite",
  "label": "Favorite Look",
  "panel": "",
  "params": "look: appearance.assign look; favorite: bool → validated look and preference request; UI library preference only, no document change or dialogs.",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/appearance.favorite.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/appearance.favorite.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/appearance.favorite.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/appearance.favorite.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/appearance.favorite.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/appearance.favorite.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/appearance.favorite.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/appearance.favorite.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/appearance.favorite.md) | metadata changed | input: introduced, output: introduced |
| [0.45.0](../../0.45.0/commands/appearance.favorite.md) | unchanged | unchanged |
| 0.43.0 (current) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/appearance.favorite.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
