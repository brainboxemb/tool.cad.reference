{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.61.0",
  "title": "drawing.dimension.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.61.0/changes/registry-drawing.dimension.edit.html"
}

**Changed** · 0.57.0 → 0.61.0

[Back to version changes](../changes.md)

Previous command: 0.57.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.edit.md)

## Registry fields

| Field or JSON Pointer | 0.57.0 | 0.61.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.57.0**

```json
"dimension: its id; set: {offset_mm?, text?: centred or {at: [x, y]}, decimals?: 0..6, override_text?: its text ({value} is its measured number as it reads alone, {{ and }} \n             a brace each; without {value} it is shown instead of the number), or null to show the number again; tolerance?: {plus, minus}, {upper, lower}, {fit: \"H7\"}, or null to remove it; direction?, reading?: a linear or length dimension's, reading? and other_side?: an angle's, diameter?: a \n             radial dimension's, direction?: a chain's, a set's or a silhouettes one's, targets?: a set's {remove?: [numbers from 0, \n             each once], add?: [corners]}, taken out first, then added after the rest, the set kept as one dimension; a drag (not a \n             set's yet), instead of offset_mm and text: text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], \n             a point its line, arc or leader passes through, each in paper mm from the sheet's lower-left corner, as inspect's layout} → \n             {dimension, changed: [fields]}. What it measures stays, a set's targets aside: to measure something else, add a new \n             one; a set its view can't measure after the change, or a target on a part the view doesn't draw, is refused. One undo \n             step, none when nothing changes; no model is evaluated."
```

**0.61.0**

```json
"dimension: its id; set: {offset_mm?, text?: centred or {at: [x, y]}, decimals?: 0..6, override_text?: its text ({value} is its measured number as it reads alone, {{ and }} \n             a brace each; without {value} it is shown instead of the number), or null to show the number again; tolerance?: {plus, minus}, {upper, lower}, {fit: \"H7\"}, or null to remove it; direction?, reading?: a linear or length dimension's, reading? and other_side?: an angle's, diameter?: a \n             radial dimension's, direction?: a chain's, a set's or a silhouettes one's, targets?: a set's {remove?: [numbers from 0, \n             each once], add?: [corners]}, taken out first, then added after the rest, the set kept as one dimension; a drag (not a \n             set's yet), instead of offset_mm and text: text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], \n             a point its line, arc or leader (a baseline set's nearest line, the end of an ordinate set's leaders) passes through, each in paper mm from the sheet's lower-left corner, as inspect's layout} → \n             {dimension, changed: [fields]}. What it measures stays, a set's targets aside: to measure something else, add a new \n             one; a set its view can't measure after the change, or a target on a part the view doesn't draw, is refused. One undo \n             step, none when nothing changes; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
