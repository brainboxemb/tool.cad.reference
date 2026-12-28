{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.gdt.datum.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.gdt.datum.inspect.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.gdt.datum.inspect.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"datum: id → the saved record, its reference's status, the frames that name its letters."
```

**0.75.0**

```json
"datum: id → the saved record, its reference's status, the frames that name its letters, and where its sheet draws it now, layout: {text_box: [4 corners], its box in paper mm from the sheet's lower-left corner: start and end along its foot, then end and start along its top; leaders: [[[x, y], [x, y]]], from what it is on to its box; triangle?: [3 corners], its base's ends either side of its apex; arrows: []}, or layout_why: why it isn't drawn, or has no triangle. Read-only."
```

Native metadata comparison only; runtime compatibility is not verified.
