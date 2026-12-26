{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.73.0",
  "title": "drawing.check — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.73.0/changes/registry-drawing.check.html"
}

**Changed** · 0.61.0 → 0.73.0

[Back to version changes](../changes.md)

Previous command: 0.61.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.check.md)

## Registry fields

| Field or JSON Pointer | 0.61.0 | 0.73.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |
| ` ribbon ` | **Not present** | ` [] ` |

#### Value pair 1: ` params `

**0.61.0**

```json
"sheet?: id or name (default: every sheet) → {sheet?, findings: [{kind, sheet, object: {kind: view|sketch|fill|dimension|centre_line|centre_mark|balloon|note|symbol|table|image|title_block|view_label|revision_tag|feature_frame|datum_feature, id}, cell?, field?, item?, why}], counts: [{kind, count}], coverage: [{feature, name, state, by?: [{kind: dimension|note, id}], why?}], coverage_counts: [{state, count}], records: [{sheet, records, limit, views: [{view, records}]}]}: what makes the drawing wrong or incomplete, in sheet order, then by the record each names. kind is one of a closed list: lost, ambiguous, unmeasurable, suppressed, failed (a dimension, balloon, note or placed symbol whose reference isn't found as one thing, can't be measured, or depends on a suppressed or failed feature; failed is also a view or centre annotation that can't be drawn, or a refused sheet note; an automatic centre mark failure names its view), overridden (a dimension whose text is typed over its value, or a title block cell whose typed text hides a value), out_of_date (a view, a dimension, balloon or note on a view, or a sketch or fill on the sheet, that a deferred drawing shows as it last was), nothing_shown (a view with nothing to measure), empty_field (a title block field with no value, as source.key; a revision field only once the drawing has a revision row; a cell whose typed text fills it is none; or a placed symbol's, each once, a prompt it doesn't answer as prompt.key), not_ballooned (a row of a parts list on the sheet that no balloon points at, by item), outside_sheet (a view outside its sheet's drawing space or over its title block; a dimension, centre annotation, balloon, image or table off the paper), overlapping_views (a view whose boundary shares paper area with another view on the same sheet, or a dimension drawn over another view than its own, its lines passing inside that view's boundary or its texts sharing area with it; why lists the other views' ids in numeric order; edge and corner contact is allowed), missing_datum (a feature control frame naming a datum letter no datum feature has), invalid_frame (a frame whose grammar the drawing's GD&T standard or its pick refuses), duplicate_datum (a datum feature whose letters another has too); a frame or datum feature's lost or ambiguous reference is lost or ambiguous as a dimension's is. coverage lists each feature of the design in timeline order, apart from the findings: covered (a dimension or note points at a face it made: an edge covers the latest feature among the faces it separates, a corner the latest among its edges' faces, a pattern's copy the pattern; by lists them), not_covered (a view draws a face it made, named from exact history, and nothing points at it), unknown (the faces a view draws of it aren't named from exact history), not_applicable (it is suppressed or rolled back, only reference parts draw it, or no view draws a face it made: a sketch, a plane). Coverage says a dimension or a note points at a feature, not that it is fully dimensioned. With sheet, the findings and the coverage are of that sheet only, and sheet echoes its id. The sheet is read as an export reads it: a deferred drawing is checked as it shows the model, with what it shows as it last was listed. Read-only: nothing is drawn or saved, and the same drawing always gives the same answer."
```

**0.73.0**

```json
"sheet?: id or name (default: every sheet) → {sheet?, findings: [{kind, sheet, object: {kind: view|sketch|fill|dimension|centre_line|centre_mark|balloon|note|symbol|table|image|title_block|view_label|revision_tag|feature_frame|datum_feature|weld_annotation, id}, cell?, field?, item?, why}], counts: [{kind, count}], coverage: [{feature, name, state, by?: [{kind: dimension|note, id}], why?}], coverage_counts: [{state, count}], records: [{sheet, records, limit, views: [{view, records}]}]}: what makes the drawing wrong or incomplete, in sheet order, then by the record each names. kind is one of a closed list: lost, ambiguous, unmeasurable, suppressed, failed (a dimension, balloon, note or placed symbol whose reference isn't found as one thing, can't be measured, or depends on a suppressed or failed feature; failed is also a view, centre annotation, feature control frame, datum feature or weld annotation that can't be drawn, a flat pattern view that leaves its perforations' holes out, or a refused sheet note; an automatic centre mark failure names its view), overridden (a dimension whose text is typed over its value, or a title block cell whose typed text hides a value), out_of_date (a view, a dimension, balloon or note on a view, or a sketch or fill on the sheet, that a deferred drawing shows as it last was), nothing_shown (a view with nothing to measure), empty_field (a title block field with no value, as source.key; a revision field only once the drawing has a revision row; a cell whose typed text fills it is none; or a placed symbol's, each once, a prompt it doesn't answer as prompt.key), not_ballooned (a row of a parts list on the sheet that no balloon points at, by item), outside_sheet (a view or an automatically placed view label outside the drawing space or over the title block; other objects off the paper), overlapping_views (a view whose boundary shares paper area with another view on the same sheet, or a dimension drawn over another view than its own, its lines passing inside that view's boundary or its texts sharing area with it; why lists the other views' ids in numeric order; edge and corner contact is allowed), missing_datum (a feature control frame naming a datum letter no datum feature has), invalid_frame (a frame whose grammar the drawing's GD&T standard or its pick refuses), duplicate_datum (a datum feature whose letters another has too); a frame, datum feature or weld annotation's lost or ambiguous reference is lost or ambiguous as a dimension's is. coverage lists each feature of the design in timeline order, apart from the findings: covered (a dimension or note points at a face it made: an edge covers the latest feature among the faces it separates, a corner the latest among its edges' faces, a pattern's copy the pattern; by lists them), not_covered (a view draws a face it made, named from exact history, and nothing points at it), unknown (the faces a view draws of it aren't named from exact history), not_applicable (it is suppressed or rolled back, only reference parts draw it, or no view draws a face it made: a sketch, a plane). Coverage says a dimension or a note points at a feature, not that it is fully dimensioned. With sheet, the findings and the coverage are of that sheet only, and sheet echoes its id. The sheet is read as an export reads it: a deferred drawing is checked as it shows the model, with what it shows as it last was listed. Read-only: nothing is drawn or saved, and the same drawing always gives the same answer."
```

Native metadata comparison only; runtime compatibility is not verified.
