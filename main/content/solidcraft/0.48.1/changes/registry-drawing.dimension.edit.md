{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.48.1",
  "title": "drawing.dimension.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.48.1/changes/registry-drawing.dimension.edit.html"
}

**Changed** · 0.45.0 → 0.48.1

[Back to version changes](../changes.md)

[Previous command](../../0.45.0/commands/drawing.dimension.edit.md)

[Current command](../commands/drawing.dimension.edit.md)

## Registry fields

| Field or JSON Pointer | 0.45.0 | 0.48.1 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.45.0**

```json
"dimension: its id; set: {offset_mm?, text?: centred or {at: [x, y]}, decimals?: 0..6, override_text?: text, or null to show the number again; direction?, reading?: a linear or length dimension's, reading? and other_side?: an angle's, diameter?: a radial dimension's, direction?: a chain's or a silhouettes one's; a drag, instead of offset_mm and text: text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], a point its line, arc or leader passes through, each in paper mm from the sheet's lower-left corner, as inspect's layout} → {dimension, changed: [fields]}. What it measures stays: to measure something else, add a new one. One undo step, none when nothing changes; no model is evaluated."
```

**0.48.1**

```json
"dimension: its id; set: {offset_mm?, text?: centred or {at: [x, y]}, decimals?: 0..6, override_text?: its text ({value} is its measured number as it reads alone, {{ and }} a brace each; without {value} it is shown instead of the number), or null to show the number again; direction?, reading?: a linear or length dimension's, reading? and other_side?: an angle's, diameter?: a radial dimension's, direction?: a chain's or a silhouettes one's; a drag, instead of offset_mm and text: text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], a point its line, arc or leader passes through, each in paper mm from the sheet's lower-left corner, as inspect's layout} → {dimension, changed: [fields]}. What it measures stays: to measure something else, add a new one. One undo step, none when nothing changes; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
