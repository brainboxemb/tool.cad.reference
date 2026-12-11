{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.61.0",
  "title": "component.paste_from_design",
  "type": "reference",
  "url": "/solidcraft/0.61.0/commands/component.paste_from_design.html"
}

[Registry JSON](../../../../solidcraft/0.61.0/commands/component.paste_from_design.json) · [Exact engine.describe JSON](../../../../solidcraft/0.61.0/describe/component.paste_from_design.json)

Paste from Another Design

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (4779e45a)](https://github.com/tangency-labs/solidcraft/tree/4779e45a4dc7e81bded1b43a708281fc55cd3988)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | component?: where it goes (default: the active one); |
| 2 | component\_path?: its placement (default: the active one, else its only one); |
| 3 | placement?: \`world\` (default) or \`origin\`, where copied components go: at the same world coordinates, or with the first one's origin on the target's origin, the others kept where they are from it (bodies always keep their world coordinates). Pastes what was copied in another design: its bodies as imported bodies (no history) in one Import feature, or its components as independent copies with their history, appearances, joints and motion (as \`component.paste\_new\`); the user parameters they use come along, renamed \`w\_2\` when taken. A component that uses what isn't in it (another body, sketch or parameter) is refused, saying what. Returns \`bodies\` and \`feature\`, or the pasted components' \`paths\` |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
component?: where it goes (default: the active one); component_path?: its placement (default: the active one, else its only one); placement?: `world` (default) or `origin`, where copied components go: at the same world coordinates, or with the first one's origin on the target's origin, the others kept where they are from it (bodies always keep their world coordinates). Pastes what was copied in another design: its bodies as imported bodies (no history) in one Import feature, or its components as independent copies with their history, appearances, joints and motion (as `component.paste_new`); the user parameters they use come along, renamed `w_2` when taken. A component that uses what isn't in it (another body, sketch or parameter) is refused, saying what. Returns `bodies` and `feature`, or the pasted components' `paths`
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "paste",
  "id": "component.paste_from_design",
  "label": "Paste from Another Design",
  "panel": "",
  "params": "component?: where it goes (default: the active one); component_path?: its placement (default: the active one, else its only one); placement?: `world` (default) or `origin`, where copied components go: at the same world coordinates, or with the first one's origin on the target's origin, the others kept where they are from it (bodies always keep their world coordinates). Pastes what was copied in another design: its bodies as imported bodies (no history) in one Import feature, or its components as independent copies with their history, appearances, joints and motion (as `component.paste_new`); the user parameters they use come along, renamed `w_2` when taken. A component that uses what isn't in it (another body, sketch or parameter) is refused, saying what. Returns `bodies` and `feature`, or the pasted components' `paths`",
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
| [0.57.0](../../0.57.0/commands/component.paste_from_design.md) | metadata changed | unchanged |
| [0.56.0](../../0.56.0/commands/component.paste_from_design.md) | unchanged | unchanged |
| [0.54.1](../../0.54.1/commands/component.paste_from_design.md) | unchanged | unchanged |
| [0.53.0](../../0.53.0/commands/component.paste_from_design.md) | unchanged | unchanged |
| [0.52.0](../../0.52.0/commands/component.paste_from_design.md) | unchanged | unchanged |
| [0.50.0](../../0.50.0/commands/component.paste_from_design.md) | unchanged | unchanged |
| [0.49.0](../../0.49.0/commands/component.paste_from_design.md) | metadata changed | unchanged |
| [0.48.1](../../0.48.1/commands/component.paste_from_design.md) | unchanged | unchanged |
| [0.45.0](../../0.45.0/commands/component.paste_from_design.md) | unchanged | unchanged |
| [0.43.0](../../0.43.0/commands/component.paste_from_design.md) | unchanged | unchanged |
| [0.42.0](../../0.42.0/commands/component.paste_from_design.md) | baseline | not compared |

Metadata changes are not a compatibility guarantee.
