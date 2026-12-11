{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assembly",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "assembly.bom.renumber",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/assembly.bom.renumber.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/assembly.bom.renumber.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/assembly.bom.renumber.json)

Renumber Items

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (4779e45a)](https://github.com/tangency-labs/solidcraft/tree/4779e45a4dc7e81bded1b43a708281fc55cd3988)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | component?, levels?, group\_by?, group\_children?, show\_purchased\_contents?, show\_suppressed\_parts?: the view, as assembly.bom takes them; |
| 2 | start?: 1; |
| 3 | step?: 1 (whole numbers, 1 to 999999); |
| 4 | order?: list (default: by part number, as an unnumbered view lists) \| item (in item-number order, closing the gaps). Numbers every row from start by step, each level on its own (in all levels, within its parent); locked rows keep their numbers and the others skip them; rows that are gone are forgotten. Saves the view's numbers, with these list options: after it, a row added takes the highest number at its level + 1 and a row removed leaves a gap until the next renumber. One undo step → the view as assembly.bom gives it |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
component?, levels?, group_by?, group_children?, show_purchased_contents?, show_suppressed_parts?: the view, as assembly.bom takes them; start?: 1; step?: 1 (whole numbers, 1 to 999999); order?: list (default: by part number, as an unnumbered view lists) | item (in item-number order, closing the gaps). Numbers every row from start by step, each level on its own (in all levels, within its parent); locked rows keep their numbers and the others skip them; rows that are gone are forgotten. Saves the view's numbers, with these list options: after it, a row added takes the highest number at its level + 1 and a row removed leaves a gap until the next renumber. One undo step → the view as assembly.bom gives it
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bom",
  "id": "assembly.bom.renumber",
  "label": "Renumber Items",
  "panel": "",
  "params": "component?, levels?, group_by?, group_children?, show_purchased_contents?, show_suppressed_parts?: the view, as assembly.bom takes them; start?: 1; step?: 1 (whole numbers, 1 to 999999); order?: list (default: by part number, as an unnumbered view lists) | item (in item-number order, closing the gaps). Numbers every row from start by step, each level on its own (in all levels, within its parent); locked rows keep their numbers and the others skip them; rows that are gone are forgotten. Saves the view's numbers, with these list options: after it, a row added takes the highest number at its level + 1 and a row removed leaves a gap until the next renumber. One undo step → the view as assembly.bom gives it",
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
| 0.61.0 (current) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/assembly.bom.renumber.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/assembly.bom.renumber.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/assembly.bom.renumber.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/assembly.bom.renumber.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/assembly.bom.renumber.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/assembly.bom.renumber.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/assembly.bom.renumber.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/assembly.bom.renumber.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/assembly.bom.renumber.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
