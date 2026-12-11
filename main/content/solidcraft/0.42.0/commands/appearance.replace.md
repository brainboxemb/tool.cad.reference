{
  "referenceBackend": "solidcraft",
  "referenceCategory": "appearance",
  "referenceKind": "command",
  "referenceVersion": "0.42.0",
  "title": "appearance.replace",
  "type": "reference",
  "url": "/solidcraft/0.42.0/commands/appearance.replace.html"
}

[Registry JSON](../../../../solidcraft/0.42.0/commands/appearance.replace.json) · [Exact engine.describe JSON](../../../../solidcraft/0.42.0/describe/appearance.replace.json)

Replace Appearance

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (1b1e940c)](https://github.com/tangency-labs/solidcraft/tree/1b1e940cc48e4d1d5d01971a4be20e2e55647066)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | from: library name \| saved look \{name,color,opacity,pbr?\} (copy appearance.list in\_design); |
| 2 | to: library name \| assignment look \{appearance? \| color, name?, opacity?, pbr?\} (appearance.assign rules; no clear). Matches the full look including name and PBR. scope?: \{bodies?: \[names\], components?: \[names or ids\]\} (a placed copy's name means the body or component it shows), at most 10000 targets; body scope includes face overrides, component scope selects only the component override. Omitted scope means all overrides, including hidden/suppressed ones; physical defaults are unchanged. Duplicate targets count once. Returns count of rewritten overrides; zero adds no history. One undo step, atomic; no dialogs. Designs above 100000 overrides refuse |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
from: library name | saved look {name,color,opacity,pbr?} (copy appearance.list in_design); to: library name | assignment look {appearance? | color, name?, opacity?, pbr?} (appearance.assign rules; no clear). Matches the full look including name and PBR. scope?: {bodies?: [names], components?: [names or ids]} (a placed copy's name means the body or component it shows), at most 10000 targets; body scope includes face overrides, component scope selects only the component override. Omitted scope means all overrides, including hidden/suppressed ones; physical defaults are unchanged. Duplicate targets count once. Returns count of rewritten overrides; zero adds no history. One undo step, atomic; no dialogs. Designs above 100000 overrides refuse
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "appearance",
  "id": "appearance.replace",
  "label": "Replace Appearance",
  "panel": "",
  "params": "from: library name | saved look {name,color,opacity,pbr?} (copy appearance.list in_design); to: library name | assignment look {appearance? | color, name?, opacity?, pbr?} (appearance.assign rules; no clear). Matches the full look including name and PBR. scope?: {bodies?: [names], components?: [names or ids]} (a placed copy's name means the body or component it shows), at most 10000 targets; body scope includes face overrides, component scope selects only the component override. Omitted scope means all overrides, including hidden/suppressed ones; physical defaults are unchanged. Duplicate targets count once. Returns count of rewritten overrides; zero adds no history. One undo step, atomic; no dialogs. Designs above 100000 overrides refuse",
  "shortcut": null,
  "tab": ""
}
```

## Version history

| Version | Registry | Typed schema |
| --- | --- | --- |
| [0.61.0](../../0.61.0/commands/appearance.replace.md) | unchanged | unchanged |
| [0.57.0](../../0.57.0/commands/appearance.replace.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/appearance.replace.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/appearance.replace.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/appearance.replace.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/appearance.replace.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/appearance.replace.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/appearance.replace.md) | unchanged | unchanged |
| [0.48.1](../../0.48.1/commands/appearance.replace.md) | unchanged | input: introduced, output: introduced |
| [0.45.0](../../0.45.0/commands/appearance.replace.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/appearance.replace.md) | unchanged | unchanged |
| 0.42.0 (current) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
