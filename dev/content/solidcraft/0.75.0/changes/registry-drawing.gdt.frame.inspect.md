{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.gdt.frame.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.gdt.frame.inspect.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.gdt.frame.inspect.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"frame: id → the saved record, its text, its reference's status and why it needs attention (a datum letter no datum feature has, a grammar the standard or pick refuses, a lost reference)."
```

**0.75.0**

```json
"frame: id → the saved record, its text, its reference's status and why it needs attention (a datum letter no datum feature has, a grammar the standard or pick refuses, a lost reference), and where its sheet draws it now, layout: {text_box: [4 corners], its box in paper mm from the sheet's lower-left corner: start and end along its foot, then end and start along its top; leaders: [[[x, y], [x, y]]], from what it controls to its box (none on a dimension); arrows: [{tip, points: the unit direction}]}, or layout_why: why it isn't drawn. Read-only."
```

Native metadata comparison only; runtime compatibility is not verified.
