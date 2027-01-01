{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.dimension.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.dimension.edit.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.dimension.edit.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"dimension: its id; set: {offset_mm?: signed, as add's, on the view's own axes (positive above or left, and a turned view turns those sides with it; an ordinate set uses the other side, or moves closer, where its own would lie over another view or off the paper), text?: centred or {at: [x, y]}, decimals?: 0..6, text_height?: the height its text is set at, in millimetres, 1 to 50, or null to set it at the drawing's again, length_format?: decimal or fractional_inch, or null to write its length as the drawing does again, fraction_denominator?: 2, 4, 8, 16, 32 or 64 (alone, the fraction of a fractional one), alternate_unit?: drawing (the drawing's again), none, or {unit, decimals, place}, override_text?: its text ({value} is its measured number as it reads alone, {{ and }} a brace each; without {value} it is shown instead of the number), or null to show the number again; first_end?, second_end?: as add's, each filled_arrow, closed_arrow, open_arrow, oblique, dot, open_circle or none, or null for its sheet's; tolerance?: {plus, minus}, {upper, lower}, {fit: \"H7\"}, or null to remove it; role?: normal, auxiliary (in parentheses) or exact (boxed), an auxiliary or exact one without a tolerance; direction?, reading?: a linear or length dimension's, reading? and other_side?: an angle's, diameter?: a radial dimension's, direction?: a chain's, a set's or a silhouettes one's, targets?: a set's {remove?: [numbers from 0, each once], add?: [corners or centre annotations, as add's]}, taken out first, then added after the rest, the set kept as one dimension; a drag (not a set's yet), instead of offset_mm and text: text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], a point its line, arc or leader (a baseline set's nearest line, the end of an ordinate set's leaders) passes through, each in paper mm from the sheet's lower-left corner, as inspect's layout} → {dimension, changed: [fields]}. For cylinder, faces and silhouettes dimensions, a drag can refuse a line between the measured ends. If so, place it past an end. What it measures stays, a set's targets aside: to measure something else, add a new one; a set its view can't measure after the change, or a target on a part the view doesn't draw, is refused. One undo step, none when nothing changes; no model is evaluated."
```

**0.79.0**

```json
"dimension: its id; set: {offset_mm?: signed, as add's, on the view's own axes (positive above or left, and a turned view turns those sides with it; an ordinate set uses the other side, or moves closer, where its own would lie over another view or off the paper), text?: centred or {at: [x, y]}, decimals?: 0..6, text_height?: the height its text is set at, in millimetres, 1 to 50, or null to set it at the drawing's again, text_direction?: aligned (with and above its line) or unidirectional (horizontal), or null to sit as the drawing's standard sets it again, length_format?: decimal or fractional_inch, or null to write its length as the drawing does again, fraction_denominator?: 2, 4, 8, 16, 32 or 64 (alone, the fraction of a fractional one), alternate_unit?: drawing (the drawing's again), none, or {unit, decimals, place}, override_text?: its text ({value} is its measured number as it reads alone, {{ and }} a brace each; without {value} it is shown instead of the number), or null to show the number again; first_end?, second_end?: as add's, each filled_arrow, closed_arrow, open_arrow, oblique, dot, open_circle or none, or null for its sheet's; tolerance?: {plus, minus}, {upper, lower}, {fit: \"H7\"}, or null to remove it; role?: normal, auxiliary (in parentheses) or exact (boxed), an auxiliary or exact one without a tolerance (both refused while it shows those of the sketch dimension it was brought in from: sketch.dimension_tolerance changes them there); direction?, reading?: a linear or length dimension's, reading? and other_side?: an angle's, diameter?: a radial dimension's, linear?: a diameter's way as a linear dimension, or null for a leader again, direction?: a chain's, a set's or a silhouettes one's, targets?: a set's {remove?: [numbers from 0, each once], add?: [corners or centre annotations, as add's]}, taken out first, then added after the rest, the set kept as one dimension; a drag (not a set's yet), instead of offset_mm and text: text_to_mm?: [x, y], where its text's centre goes, or line_through_mm?: [x, y], a point its line, arc or leader (a baseline set's nearest line, the end of an ordinate set's leaders) passes through, each in paper mm from the sheet's lower-left corner, as inspect's layout} → {dimension, changed: [fields], warnings?: a sketch dimension's tolerance it no longer shows, as another direction or other_side measures another size}. For cylinder, faces and silhouettes dimensions, a drag can refuse a line between the measured ends. If so, place it past an end. What it measures stays, a set's targets aside: to measure something else, add a new one; a set its view can't measure after the change, or a target on a part the view doesn't draw, is refused. One undo step, none when nothing changes; no model is evaluated."
```

Native metadata comparison only; runtime compatibility is not verified.
