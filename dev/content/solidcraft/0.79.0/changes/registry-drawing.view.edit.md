{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.edit — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.view.edit.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.edit.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"view: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); set: {align?: {bend: number, to: horizontal|vertical} or longest_edge (flat views only, resolve once to ordinary rotation, cannot accompany rotation); scale?, visual_style?, reference_style?, reference_hides_model?, tangent_edges?, line_group?: an ISO 128 line group by its wide line (0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2), source?: {occurrences: [[ids…]]}, hide?: [[ids…]], hide_bodies?: [{path, body}], shows?: all|design (design is refused on a view of a linked design or a flat pattern view) as drawing.view.snapshot's, exploded?, pose?, overlays?, configuration?: as drawing.view.base's: each a value, or null to follow the parent (a base or flat pattern view's scale follows its sheet's, and it keeps a scale when its sheet has none; a base view's line group follows its sheet's, then its drawing's); reference_shown_percent?; view?: a base view's direction; line?: a section view's cutting line, as drawing.view.section takes it and checked for kind and shape by the same rules, but a line that misses the part is kept, so a drag can cross empty paper (the cut moves; the view stays where it is placed, keeps its letter and looks the new line's arrows' way); place?: {at: [x, y]} or {aligned: n}; linked?: a projected view's display settings all following its parent (true) or all its own, as they are now (false); axonometry?: a pictorial view's, as drawing.view.projected takes it; boundary? or boundary_mm?: a detail view's region, as drawing.view.detail takes it; border?: whether a detail view draws its region's outline round itself; name?: what the view is called wherever the app names it, one line of at most 256 bytes, printed as the view's label's name line when the label has none of its own (\"\" for the name the app gives it)} → {view, changed: [fields], followers: [the views projected from it whose settings changed with it], outside?: [it and the views lined up with it, when it moved or changed size and their boundary leaves the sheet's drawing space or lies over its title block, none moved back in]}. One undo step; no model is evaluated, but to check a new source, hide or hide_bodies, a view of another configuration evaluates a copy of the design; the design is unchanged. Use set.hatch_thin_faces (boolean, default false) to hatch thin faces of a section view. Offset sections keep solid fill."
```

**0.79.0**

```json
"view: a saved view's id or unambiguous saved Browser name, printed label text, or structural label (trimmed, case-sensitive; ids take priority); set: {align?: {bend: number, to: horizontal|vertical} or longest_edge (flat views only, resolve once to ordinary rotation, cannot accompany rotation); scale?, visual_style?, reference_style?, reference_hides_model?, tangent_edges?, line_group?: an ISO 128 line group by its wide line (0.25, 0.35, 0.5, 0.7, 1, 1.4 or 2), source?: {occurrences: [[ids…]]}, hide?: [[ids…]], hide_bodies?: [{path, body}], shows?: all|design (design is refused on a view of a linked design or a flat pattern view) as drawing.view.snapshot's, exploded?, pose?, overlays?, configuration?, thread_symbols?: as drawing.view.base's: each a value, or null to follow the parent (a base or flat pattern view's scale follows its sheet's, and it keeps a scale when its sheet has none; a base view's line group follows its sheet's, then its drawing's); reference_shown_percent?; view?: a base view's direction, as drawing.view.snapshot's; line?: a section view's cutting line, as drawing.view.section takes it and checked for kind and shape by the same rules, but a line that misses the part is kept, so a drag can cross empty paper (the cut moves; the view stays where it is placed, keeps its letter and looks the new line's arrows' way); line_align?: horizontal|vertical (a full section's line turned about its middle to lie so on the sheet, its length and sense kept) or parent_centre (moved across itself through its parent's centre), resolved once into line (give one); place?: {at: [x, y]} or {aligned: n}; linked?: a projected view's display settings all following its parent (true) or all its own, as they are now (false); axonometry?: a pictorial view's, as drawing.view.projected takes it; boundary? or boundary_mm?: a detail view's region, as drawing.view.detail takes it; border?: whether a detail view draws its region's outline round itself; name?: what the view is called wherever the app names it, one line of at most 256 bytes, printed as the view's label's name line when the label has none of its own (\"\" for the name the app gives it); body?: the sheet metal body whose flat a flat pattern view shows, by name (refused while a dimension or a hardware callout on the view reads the flat it shows now)} → {view, changed: [fields], followers: [the views projected from it whose settings changed with it], outside?: [it and the views lined up with it, when it moved or changed size and their boundary leaves the sheet's drawing space or lies over its title block, none moved back in]}. One undo step; no model is evaluated, but to check a new source, hide or hide_bodies, a view of another configuration or with thread symbols evaluates a copy of the design; the design is unchanged. Use set.hatch_thin_faces (boolean, default false) to hatch thin faces of a section view. Offset sections keep solid fill."
```

Native metadata comparison only; runtime compatibility is not verified.
