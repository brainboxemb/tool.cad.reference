{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.52.0",
  "title": "view.ground_shadow — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.52.0/changes/schema-view.ground_shadow.html"
}

**Changed** · 0.50.0 → 0.52.0

[Back to version changes](../changes.md)

[Previous command](../../0.50.0/commands/view.ground_shadow.md)

[Current command](../commands/view.ground_shadow.md)

## Input: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs ` | **Not present** | ` {"GroundShadowMode": {"enum": ["off", "ellipse", "projected"], "type": "string"}} ` |
| ` /description ` | See value pair 2 | See value pair 2 |
| ` /properties/mode ` | **Not present** | ` {"$ref": "#/$defs/GroundShadowMode", "description": "A style choice is used instead of the legacy visibility flag."} ` |
| ` /properties/on/description ` | ` "True shows it or starts it, false hides it or stops it; omitted toggles it." ` | ` "True shows the stored style, false hides it; omitted toggles visibility." ` |
| ` /title ` | ` "DisplayToggleParams" ` | ` "GroundShadowParams" ` |

#### Value pair 2: ` /description `

**0.50.0**

```json
"Show or hide a viewport display setting: the Grid, the Ground Shadow or Continuous Orbit. The\nthree commands read the one key the same way (`cmd/view_navigation.rs`'s `view_toggle`), so one\ncontract describes all three. Omitting the key asks the UI to toggle the setting; `null` is not\nomitting it, which is what the handlers have always refused."
```

**0.52.0**

```json
"Select a ground-shadow style, or retain the existing on/off/toggle request."
```

## Output: modified

| Field or JSON Pointer | 0.50.0 | 0.52.0 |
| --- | --- | --- |
| ` /$defs ` | **Not present** | ` {"GroundShadowMode": {"enum": ["off", "ellipse", "projected"], "type": "string"}} ` |
| ` /description ` | ` "What the viewport display toggles answer: the flag they were given, and nothing when the call\nasked for a toggle. The UI applies the echo; the setting is the app's, never saved in the design." ` | **Not present** |
| ` /properties/mode ` | **Not present** | ` {"anyOf": [{"$ref": "#/$defs/GroundShadowMode"}, {"type": "null"}]} ` |
| ` /properties/param_warnings/description ` | ` "In the warn parameter-check mode: what the call's parameters got wrong." ` | **Not present** |
| ` /title ` | ` "DisplayToggleResult" ` | ` "GroundShadowReply" ` |

Native metadata comparison only; runtime compatibility is not verified.
