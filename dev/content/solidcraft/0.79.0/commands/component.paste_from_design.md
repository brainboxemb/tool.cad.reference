{
  "referenceBackend": "solidcraft",
  "referenceCategory": "component",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "component.paste_from_design",
  "type": "reference",
  "url": "/solidcraft/0.79.0/commands/component.paste_from_design.html"
}

[Registry JSON](../../../../solidcraft/0.79.0/commands/component.paste_from_design.json) · [Exact engine.describe JSON](../../../../solidcraft/0.79.0/describe/component.paste_from_design.json)

Paste from Another Design

**Typed schema status:** Input — Native null; Output — Native null.

[Recorded upstream source (5aa5a232)](https://github.com/tangency-labs/solidcraft/tree/5aa5a2321c2b3c37799ce69174d7ccbf438618ff)

## Input JSON Schema

Upstream returned null: no typed schema is published for this field.

## Derived parameter reference

Reading aid derived from the native registry parameter summary, not a JSON Schema. Groups are visual only; types, requiredness and defaults are not inferred. See Registry metadata for the exact native text.

| Group | Native parameter declaration |
| --- | --- |
| 1 | component?: where it goes (default: the active one); |
| 2 | component\_path?: its placement (default: the active one, else its only one); |
| 3 | placement?: \`world\` (default) or \`origin\`, where copied components go: at the same world coordinates, or with the first one's origin on the target's origin, the others kept where they are from it (bodies always keep their world coordinates). Pastes what was copied in another design: its bodies as imported bodies (no history) in one Import feature, or its components as independent copies with their history, appearances, joints and motion (as \`component.paste\_new\`); the user parameters they use come along, renamed \`w\_2\` when taken. A component that uses what isn't in it (another body, sketch or parameter) is refused, saying what. Returns \`bodies\` and \`feature\`, or the pasted components' \`paths\` (and \`notices\` naming what could not come across, such as a part's move typed in another design's units) |

## Output JSON Schema

Upstream returned null: no typed schema is published for this field.

## Registry metadata

Native parameter summary:

```text
component?: where it goes (default: the active one); component_path?: its placement (default: the active one, else its only one); placement?: `world` (default) or `origin`, where copied components go: at the same world coordinates, or with the first one's origin on the target's origin, the others kept where they are from it (bodies always keep their world coordinates). Pastes what was copied in another design: its bodies as imported bodies (no history) in one Import feature, or its components as independent copies with their history, appearances, joints and motion (as `component.paste_new`); the user parameters they use come along, renamed `w_2` when taken. A component that uses what isn't in it (another body, sketch or parameter) is refused, saying what. Returns `bodies` and `feature`, or the pasted components' `paths` (and `notices` naming what could not come across, such as a part's move typed in another design's units)
```

```json
{
  "disabled_reason": null,
  "enabled": true,
  "icon": "paste",
  "id": "component.paste_from_design",
  "label": "Paste from Another Design",
  "panel": "",
  "params": "component?: where it goes (default: the active one); component_path?: its placement (default: the active one, else its only one); placement?: `world` (default) or `origin`, where copied components go: at the same world coordinates, or with the first one's origin on the target's origin, the others kept where they are from it (bodies always keep their world coordinates). Pastes what was copied in another design: its bodies as imported bodies (no history) in one Import feature, or its components as independent copies with their history, appearances, joints and motion (as `component.paste_new`); the user parameters they use come along, renamed `w_2` when taken. A component that uses what isn't in it (another body, sketch or parameter) is refused, saying what. Returns `bodies` and `feature`, or the pasted components' `paths` (and `notices` naming what could not come across, such as a part's move typed in another design's units)",
  "ribbon": [],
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
| 0.79.0 (current) | unchanged | unchanged |
| 0.77.0 | unchanged | unchanged |
| 0.76.0 | unchanged | unchanged |
| 0.75.0 | unchanged | unchanged |
| 0.74.0 | unchanged | unchanged |
| 0.73.0 | metadata changed | unchanged |
| 0.61.0 | unchanged | unchanged |
| 0.57.0 | metadata changed | unchanged |
| 0.56.0 | unchanged | unchanged |
| 0.54.1 | unchanged | unchanged |
| 0.53.0 | unchanged | unchanged |
| 0.52.0 | unchanged | unchanged |
| 0.50.0 | unchanged | unchanged |
| 0.49.0 | metadata changed | unchanged |
| 0.48.1 | unchanged | unchanged |
| 0.45.0 | unchanged | unchanged |
| 0.43.0 | unchanged | unchanged |
| 0.42.0 | baseline | not compared |

Metadata changes are not a compatibility guarantee.
