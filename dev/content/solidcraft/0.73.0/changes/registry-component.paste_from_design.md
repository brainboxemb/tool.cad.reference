{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "component.paste_from_design — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-component.paste_from_design.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/component.paste_from_design.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"component?: where it goes (default: the active one); component_path?: its placement (default: the active one, else its only one); placement?: `world` (default) or `origin`, where copied components go: at the same world coordinates, or with the first one's origin on the target's origin, the others kept where they are from it (bodies always keep their world coordinates). Pastes what was copied in another design: its bodies as imported bodies (no history) in one Import feature, or its components as independent copies with their history, appearances, joints and motion (as `component.paste_new`); the user parameters they use come along, renamed `w_2` when taken. A component that uses what isn't in it (another body, sketch or parameter) is refused, saying what. Returns `bodies` and `feature`, or the pasted components' `paths`"
```

**0.73.0**

```json
"component?: where it goes (default: the active one); component_path?: its placement (default: the active one, else its only one); placement?: `world` (default) or `origin`, where copied components go: at the same world coordinates, or with the first one's origin on the target's origin, the others kept where they are from it (bodies always keep their world coordinates). Pastes what was copied in another design: its bodies as imported bodies (no history) in one Import feature, or its components as independent copies with their history, appearances, joints and motion (as `component.paste_new`); the user parameters they use come along, renamed `w_2` when taken. A component that uses what isn't in it (another body, sketch or parameter) is refused, saying what. Returns `bodies` and `feature`, or the pasted components' `paths` (and `notices` naming what could not come across, such as a part's move typed in another design's units)"
```

Native metadata comparison only; runtime compatibility is not verified.
