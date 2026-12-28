{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.auto_center_mark.exclude — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.auto_center_mark.exclude.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.auto_center_mark.exclude.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); edge: model edge pick with optional occurrence path: a rim of a centre mark, or of a round feature whose centre line it drops; or reference: that rim as drawing.scene's auto_marks or inspect name it, instead of edge. Refused on a view that draws another configuration or position. One undo step."
```

**0.75.0**

```json
"view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); edge: model edge pick with optional occurrence path: a rim of a centre mark (an arc's too, whatever the view's kinds draw now), or of a round feature whose centre line it drops; or reference: that rim as drawing.scene's auto_marks or inspect name it, instead of edge. Refused on a view that draws another configuration or position. One undo step."
```

Native metadata comparison only; runtime compatibility is not verified.
