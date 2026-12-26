{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.auto_center_mark.include — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.auto_center_mark.include.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.auto_center_mark.include.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"view: id; reference: saved exclusion as returned by inspect, even when lost; allowed on a view that draws another configuration or position, to clean up a saved rule. One undo step."
```

**0.73.0**

```json
"view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); reference: saved exclusion as returned by inspect, even when lost, or all: true for every one of the view's; allowed on a view that draws another configuration or position, to clean up a saved rule. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
