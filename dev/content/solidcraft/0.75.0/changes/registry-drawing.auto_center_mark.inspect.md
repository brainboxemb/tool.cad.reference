{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.75.0",
  "title": "drawing.auto_center_mark.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.75.0/changes/registry-drawing.auto_center_mark.inspect.html"
}

**Changed** · 0.74.0 → 0.75.0

[Back to version changes](../changes.md)

Previous command: 0.74.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.auto_center_mark.inspect.md)

## Registry fields

| Field or JSON Pointer | 0.74.0 | 0.75.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.74.0**

```json
"view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority) → {view, enabled, exclusions: [{reference, status, why?, exact, candidates?}], changed, reason?, bolt_circles?: [{centre, diameter, marks}], no_bolt_circle?: [{body?, path?, holes, why}]}: the saved exclusions and their reference statuses, and, when automatic marks are on, why the current model cannot be scanned for them, the bolt circles the view's holes make (model millimetres; read before exclusions, each drawn while any of its marks is) and, for each placed body with none, why (fewer than three hole centres, not on one circle, not evenly round it, or more than 64). All are read from the model and the view's settings as they are now. A deferred drawing's sheet keeps showing the marks and failures it last drew until drawing.update, and drawing.scene lists that view in out_of_date meanwhile."
```

**0.75.0**

```json
"view: id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority) → {view, enabled, exclusions: [{reference, status, why?, exact, candidates?}], changed, reason?, kinds?, own_kinds?, grid_lines?: [{ends, marks}], bolt_circles?: [{centre, diameter, marks}], no_bolt_circle?: [{body?, path?, holes, why}]}: the saved exclusions and their reference statuses, and, when automatic marks are on, why the current model cannot be scanned for them, the bolt circles the view's holes make (model millimetres; read before exclusions, each drawn while any of its marks is) and, for each placed body with none, why (fewer than three hole centres, not on one circle, not evenly round it, or more than 64), and the centre lines through the rows and columns of its hole grids while its kinds draw them (model millimetres, read before exclusions). All are read from the model and the view's settings as they are now. A deferred drawing's sheet keeps showing the marks and failures it last drew until drawing.update, and drawing.scene lists that view in out_of_date meanwhile."
```

Native metadata comparison only; runtime compatibility is not verified.
