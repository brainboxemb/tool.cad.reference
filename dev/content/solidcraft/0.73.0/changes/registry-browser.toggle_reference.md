{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "browser.toggle_reference — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-browser.toggle_reference.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/browser.toggle_reference.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"(no parameters) all reference geometry: the origin (point, axes, planes), every construction plane, axis and point, and every sketch;          hidden when any of it shows, shown otherwise (showing does not show a sketch a feature uses unless it was shown on its own).          Bodies and joints keep their state. Saved with the design and undone like browser.visibility"
```

**0.73.0**

```json
"(no parameters) all reference geometry: the origin (point, axes, planes), every construction plane, axis and point, and every sketch; hidden when any of it shows, shown otherwise (showing does not show a sketch a feature uses unless it was shown on its own). Bodies and joints keep their state. Saved with the design and undone like browser.visibility"
```

Native metadata comparison only; runtime compatibility is not verified.
