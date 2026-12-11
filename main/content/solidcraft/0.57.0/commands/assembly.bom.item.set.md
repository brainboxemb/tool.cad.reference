{
  "referenceBackend": "solidcraft",
  "referenceCategory": "assembly",
  "referenceKind": "command",
  "referenceVersion": "0.57.0",
  "title": "assembly.bom.item.set",
  "type": "reference",
  "url": "/solidcraft/0.57.0/commands/assembly.bom.item.set.html"
}

[Registry JSON](../../../../solidcraft/0.57.0/commands/assembly.bom.item.set.json) · [Exact engine.describe JSON](../../../../solidcraft/0.57.0/describe/assembly.bom.item.set.json)

Change Item Number

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (7e2995b7)](https://github.com/tangency-labs/solidcraft/tree/7e2995b7b28dc8bde00ff9159c191839a95634f6)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | component?, levels?, group\_by?, group\_children?, show\_purchased\_contents?, show\_suppressed\_parts?: the view, as assembly.bom takes them; |
| 2 | row: the row's item as the view shows it now ("3", or "1.2" under row 1); |
| 3 | item?: 1 to 999999 (a number another row has is allowed: both are marked duplicate); |
| 4 | locked?: true\|false (a renumber keeps a locked number). A view not numbered yet is numbered first, every row keeping the number it shows. One undo step → the view as assembly.bom gives it, with duplicates: \[item numbers used twice at the row's level\] |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
component?, levels?, group_by?, group_children?, show_purchased_contents?, show_suppressed_parts?: the view, as assembly.bom takes them; row: the row's item as the view shows it now ("3", or "1.2" under row 1); item?: 1 to 999999 (a number another row has is allowed: both are marked duplicate); locked?: true|false (a renumber keeps a locked number). A view not numbered yet is numbered first, every row keeping the number it shows. One undo step → the view as assembly.bom gives it, with duplicates: [item numbers used twice at the row's level]
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "bom",
  "id": "assembly.bom.item.set",
  "label": "Change Item Number",
  "panel": "",
  "params": "component?, levels?, group_by?, group_children?, show_purchased_contents?, show_suppressed_parts?: the view, as assembly.bom takes them; row: the row's item as the view shows it now (\"3\", or \"1.2\" under row 1); item?: 1 to 999999 (a number another row has is allowed: both are marked duplicate); locked?: true|false (a renumber keeps a locked number). A view not numbered yet is numbered first, every row keeping the number it shows. One undo step → the view as assembly.bom gives it, with duplicates: [item numbers used twice at the row's level]",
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
| [0.61.0](../../0.61.0/commands/assembly.bom.item.set.md) | unchanged | unchanged |
| 0.57.0 (current) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/assembly.bom.item.set.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/assembly.bom.item.set.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/assembly.bom.item.set.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/assembly.bom.item.set.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/assembly.bom.item.set.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/assembly.bom.item.set.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/assembly.bom.item.set.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/assembly.bom.item.set.md) | added | not compared |

Metadata changes are not a compatibility guarantee.
