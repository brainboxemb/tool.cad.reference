{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "view.orbit_mode — typed schema changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/schema-view.orbit_mode.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/view.orbit_mode.md)

## Input: modified

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` /description ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` /description `

**0.61.0**

```json
"Show or hide a viewport display setting: the Grid, the Ground Shadow or Continuous Orbit. The\nthree commands read the one key the same way (`cmd/view_navigation.rs`'s `view_toggle`), so one\ncontract describes all three. Omitting the key asks the UI to toggle the setting; `null` is not\nomitting it, which is what the handlers have always refused."
```

**0.73.0**

```json
"Viewport settings such as Grid and Quick Measurement share `view_toggle` and this contract.\nOmitting the key asks the UI to toggle the setting. An explicit `null` is invalid."
```

Native metadata comparison only; runtime compatibility is not verified.
