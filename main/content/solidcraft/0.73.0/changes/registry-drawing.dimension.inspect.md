{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.dimension.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.dimension.inspect.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.inspect.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"dimension: its id → {dimension, view, record: as saved, status: ok, overridden, ambiguous, suppressed, failed, lost or unmeasurable, why?, value? (model mm, or degrees for an angle; a chain's overall, a set's farthest target), foreshortened?, text? \n             (none for a chain or a set; its text with {value} filled in), measured_text?: its number as it reads with no text of its own, \n             members?: a chain's [{value, text}] from its first point, or a set's for each target, last_good? (the value it last read, kept when the design \n             is saved, when it has none now), exact, candidates?: [{edge: {body, index}}, {corner: [x, y, z]} or {face: {body, index}}]: what an ambiguous name finds, or a lost one's leads; one of a slot's kind passes back to drawing.dimension.repair as it stands, warnings?: its view edited since to leave out a part it measures, layout?: where it sits on its view's sheet now, in paper mm from the sheet's lower-left corner, its lines before an arrowhead stops one: {extension_lines, dimension_lines: [[[x, y], ..]], arrows: [{tip, points: the unit direction}], text_boxes: [[4 corners]]: start and end on the line's side, then end and start on the far side} (none when it isn't drawn; one the sheet leaves out for its limits, or on a view whose lines fail, still has one, and drawing.scene's drawn says; none while its text waits for a font, which is never waited for here), layout_why?: why it has no layout, or no box for its text, when status doesn't say}. Read-only; no model is evaluated."
```

**0.73.0**

```json
"dimension: its id → {dimension, view, record: as saved, status: ok, overridden, ambiguous, suppressed, failed, lost or unmeasurable, why?, value? (model mm, or degrees for an angle; a chain's overall, a set's farthest target), foreshortened?, first_end, second_end: how its lines end at each end, its own or its sheet's, text? (none for a chain or a set; its text with {value} filled in), measured_text?: its number as it reads with no text of its own, members?: a chain's [{value, text}] from its first point, or a set's for each target, last_good? (the value it last read, kept when the design is saved, when it has none now), exact, candidates?: [{edge: {body, index}}, {corner: [x, y, z]} or {face: {body, index}}]: what an ambiguous name finds, or a lost one's leads; one of a slot's kind passes back to drawing.dimension.repair as it stands, warnings?: its view edited since to leave out a part it measures, layout?: where it sits on its view's sheet now, in paper mm from the sheet's lower-left corner, its lines before an arrowhead stops one: {extension_lines, dimension_lines: [[[x, y], ..]], arrows: [{tip, points: the unit direction, end: first or second}], text_boxes: [[4 corners]]: start and end on the line's side, then end and start on the far side} (none when it isn't drawn; one the sheet leaves out for its limits, or on a view whose lines fail, still has one, and drawing.scene's drawn says; none while its text waits for a font, which is never waited for here), layout_why?: why it has no layout, or no box for its text, when status doesn't say}. Read-only; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
