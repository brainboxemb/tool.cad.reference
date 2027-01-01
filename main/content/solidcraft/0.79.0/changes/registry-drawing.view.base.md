{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.base — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.view.base.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.base.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"sheet: id or name; view?: as drawing.view.snapshot's (front by default); scale?: \"paper:model\" (default: the sheet's scale when it has one, which the view then follows, else the largest preset scale at which it keeps the room two rows of dimensions take to the sheet's drawing border and title block, centred where it goes, or 1:1 with nothing to measure, and saved); position_mm?: [x, y] for its centre (default the sheet's centre; with its scale fitted, the middle of the room above, below or beside the title block when that holds it at a larger preset); visual_style?, reference_style?, reference_hides_model?, reference_shown_percent?, tangent_edges?, source?: {occurrences: [[ids…]]}, hide?: [[ids…]], hide_bodies?: [{path, body}], shows?: all|design (as drawing.view.snapshot's), exploded?: \"assembled\" (default) or an exploded view of the design by its name or id, pose?: \"designed\" (default), [{joint: id or name, values: [as joint.drive takes them]}] or {study: id or name, step: a whole step of its timeline}, overlays?: up to 8 other positions, each as pose takes one, drawn over its own in narrow phantom lines (the parts each moves, visible lines only), configuration?: \"active\" (default) or a row of the design's configuration table by its name or id: settings it sets itself (each left out follows the default) → {view, sheet, scale: {text, factor, fitted}, boundary_mm, outside?: [it, when its boundary leaves the sheet's drawing space or lies over its title block]}. A view of the drawing's design. One undo step; a view of another configuration evaluates a copy of the design; the design is unchanged."
```

**0.79.0**

```json
"sheet: id or name; view?: as drawing.view.snapshot's (front by default); scale?: \"paper:model\" (default: the sheet's scale when it has one, which the view then follows, else the largest preset scale at which it keeps the room two rows of dimensions take to the sheet's drawing border and title block, centred where it goes, or 1:1 with nothing to measure, and saved); position_mm?: [x, y] for its centre (default the sheet's centre; with its scale fitted, the middle of the room above, below or beside the title block when that holds it at a larger preset); visual_style?, reference_style?, reference_hides_model?, reference_shown_percent?, tangent_edges?, source?: {occurrences: [[ids…]]}, hide?: [[ids…]], hide_bodies?: [{path, body}], shows?: all|design (as drawing.view.snapshot's), exploded?: \"assembled\" (default) or an exploded view of the design by its name or id, pose?: \"designed\" (default), [{joint: id or name, values: [as joint.drive takes them]}] or {study: id or name, step: a whole step of its timeline}, overlays?: up to 8 other positions, each as pose takes one, drawn over its own in narrow phantom lines (the parts each moves, visible lines only), configuration?: \"active\" (default) or a row of the design's configuration table by its name or id, thread_symbols?: true draws the design's modeled threads as thread symbols, from a copy of the design with them uncut (default false; not in a shaded or flat pattern view): settings it sets itself (each left out follows the default) → {view, sheet, scale: {text, factor, fitted}, boundary_mm, outside?: [it, when its boundary leaves the sheet's drawing space or lies over its title block]}. A view of the drawing's design. One undo step; a view of another configuration or with thread symbols evaluates a copy of the design; the design is unchanged."
```

Native metadata comparison only; runtime compatibility is not verified.
