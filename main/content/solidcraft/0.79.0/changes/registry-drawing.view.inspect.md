{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.inspect — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.view.inspect.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.inspect.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"view: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority) → {view, sheet, kind: base|projected|flat, source, parent?, side?, axonometry? (a pictorial view's), boundary? and border? (a detail view's region on its parent's plane, and whether it draws the region's outline round itself), direction, place: {at: [x, y]} or {aligned: n}, settings: {scale, visual_style, reference_style, reference_hides_model, tangent_edges, occurrences (null: every body), exploded (\"assembled\" or {view: id}), pose (\"designed\", {joints: [...]} as saved, in radians and mm, or {study: {id, step}}; with drawn?, skipped? and study? for a position of its own), overlays (the other positions it draws over its own in phantom lines: a list of positions as pose shows one, with drawn: what each draws), configuration (\"active\" or {row: id}, with drawn: {id, name} or null, and errors?), hide: {value, from: this|parent|default, parent?, set}, hide_bodies: as hide, [{path, body}] or null, shows: as hide, all|design}, unmatched?: [the hide_bodies entries that name no body the design places there now, as {path, body}: renamed or deleted since], bodies: [{path, body, drawn}: every body its design places, before source, hide and hide_bodies, and whether the view draws it now (false for one the design hides when shows: design)], reference_shown_percent, boundary_mm: {min, max} on the sheet (a 20 x 20 mm placeholder round the view's centre when there's nothing to measure), extents: {min, max, error_mm, status: approximate|exact (a flat pattern view's, and cut faces)|placeholder, provenance (a placeholder's reason: past_walk_limit, no_bodies, not_placed, nothing_chosen, no_exploded_view, not_posed, no_configuration, not_configured, no_flat, cut_away, not_cut or no_cut_faces; a flat pattern view's: flat_pattern; a section's of its cut faces alone: cut_faces)} in model mm on the view's plane, linked? (a projected view's display settings: true, false or \"partly\"), dimensions: [its dimensions' ids, in id order], balloons: [its balloons' ids, in id order], centre_marks: [its manual marks' ids], centre_lines: [its manual lines' ids], centre_circles: [its pitch circles' ids], choices: {visual_style, scale}}. Read-only; a view of another configuration evaluates a copy of the design; the design is unchanged. A section view (kind: section) also reports hatch_thin_faces unless it is an offset section, and cut_only (revolved|removed) when it shows its cut faces alone."
```

**0.79.0**

```json
"view: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority) → {view, sheet, kind: base|projected|flat, source, parent?, side?, axonometry? (a pictorial view's), boundary? and border? (a detail view's region on its parent's plane, and whether it draws the region's outline round itself), direction, place: {at: [x, y]} or {aligned: n}, settings: {scale, visual_style, reference_style, reference_hides_model, tangent_edges, occurrences (null: every body), exploded (\"assembled\" or {view: id}), pose (\"designed\", {joints: [...]} as saved, in radians and mm, or {study: {id, step}}; with drawn?, skipped? and study? for a position of its own), overlays (the other positions it draws over its own in phantom lines: a list of positions as pose shows one, with drawn: what each draws), configuration (\"active\" or {row: id}, with drawn: {id, name} or null, and errors?), thread_symbols (whether it draws modeled threads as symbols), hide: {value, from: this|parent|default, parent?, set}, hide_bodies: as hide, [{path, body}] or null, shows: as hide, all|design}, unmatched?: [the hide_bodies entries that name no body the design places there now, as {path, body}: renamed or deleted since], bodies: [{path, body, drawn}: every body its design places, before source, hide and hide_bodies, and whether the view draws it now (false for one the design hides when shows: design)], reference_shown_percent, boundary_mm: {min, max} on the sheet (a 20 x 20 mm placeholder round the view's centre when there's nothing to measure), extents: {min, max, error_mm, status: approximate|exact (a flat pattern view's, and cut faces)|placeholder, provenance (a placeholder's reason: past_walk_limit, no_bodies, not_placed, nothing_chosen, no_exploded_view, not_posed, no_configuration, not_configured, no_flat, cut_away, not_cut, no_cut_faces or tessellation_failed; a flat pattern view's: flat_pattern; a section's of its cut faces alone: cut_faces)} in model mm on the view's plane, linked? (a projected view's display settings: true, false or \"partly\"), dimensions: [its dimensions' ids, in id order], balloons: [its balloons' ids, in id order], centre_marks: [its manual marks' ids], centre_lines: [its manual lines' ids], centre_circles: [its pitch circles' ids], choices: {visual_style, scale}}. Read-only; a view of another configuration or with thread symbols evaluates a copy of the design; the design is unchanged. A section view (kind: section) also reports hatch_thin_faces unless it is an offset section, and cut_only (revolved|removed) when it shows its cut faces alone."
```

Native metadata comparison only; runtime compatibility is not verified.
