{
  "referenceBackend": "solidcraft",
  "referenceKind": "change-detail",
  "referenceVersion": "0.79.0",
  "title": "drawing.view.flat — registry changes",
  "type": "reference",
  "url": "/solidcraft/0.79.0/changes/registry-drawing.view.flat.html"
}

**Changed** · 0.77.0 → 0.79.0

[Back to version changes](../changes.md)

Previous command: 0.77.0 (historical snapshot; not published as HTML).

[Current command](../commands/drawing.view.flat.md)

## Registry fields

| Field or JSON Pointer | 0.77.0 | 0.79.0 |
| --- | --- | --- |
| ` params ` | See value pair 1 | See value pair 1 |

#### Value pair 1: ` params `

**0.77.0**

```json
"sheet: id or name; body?: a sheet-metal body's name (default the last one made); scale?: \"paper:model\" (default: the largest preset scale at which it keeps the room two rows of dimensions take to the sheet's drawing border and title block; saved either way); position_mm?: [x, y] for its centre (default the sheet's centre; with its scale fitted, the middle of the room above, below or beside the title block when that holds it at a larger preset); align?: {bend: number, to: horizontal|vertical} or longest_edge: resolve the current numbered bend or longest exact straight outer edge once, choosing the nearest half-turn-equivalent pose; saves ordinary rotation only, and cannot accompany turn; turn?: 0 (default), 90, 180 or 270 degrees counter-clockwise → {view, sheet, scale: {text, factor, fitted}, boundary_mm, outside?}. The flat pattern as sheet.flat_pattern reports it: its outlines, cut-outs and pockets (engraved text) as visible lines, pockets not in its top face as hidden lines, bends up as chain lines (long dash, dot) and bends down as double-chain lines (long dash, two dots), narrow. Refused as sheet.flat_pattern refuses the body. One undo step; no model is evaluated. Its perforations' holes are drawn as visible circles too, cut into the solid or not. They join the sheet after everything else on it, 3 records each, view by view from the top of the sheet down: a view whose holes don't all fit in what is left of the sheet's 100000 records leaves out all of its own, and drawing.check and the view's reason in drawing.scene and drawing.export then say how many, as do this reply's warnings when no sheet could take them."
```

**0.79.0**

```json
"sheet: id or name; body?: a sheet-metal body's name (default the last one made); scale?: \"paper:model\" (default: the largest preset scale at which it keeps the room two rows of dimensions take to the sheet's drawing border and title block; saved either way); position_mm?: [x, y] for its centre (default the sheet's centre; with its scale fitted, the middle of the room above, below or beside the title block when that holds it at a larger preset); align?: {bend: number, to: horizontal|vertical} or longest_edge: resolve the current numbered bend or longest exact straight outer edge once, choosing the nearest half-turn-equivalent pose; saves ordinary rotation only, and cannot accompany turn; turn?: 0 (default), 90, 180 or 270 degrees counter-clockwise → {view, sheet, scale: {text, factor, fitted}, boundary_mm, outside?}. The flat pattern as sheet.flat_pattern reports it: its outlines, cut-outs and pockets (engraved text) as visible lines, pockets not in its top face as hidden lines, bends up as chain lines (long dash, dot) and bends down as double-chain lines (long dash, two dots), narrow. Refused as sheet.flat_pattern refuses the body. One undo step; no model is evaluated. Its slits (cuts with no width, such as a tear relief's) are drawn as visible lines, its roll_lines as narrow solid lines, and its beads' centre lines and footprints as narrow dashed lines, whichever side they stand out of. Its perforations' holes are drawn as visible circles too, cut into the solid or not. They join the sheet after everything else on it, 3 records each, view by view from the top of the sheet down: a view whose holes don't all fit in what is left of the sheet's 100000 records leaves out all of its own, and drawing.check and the view's reason in drawing.scene and drawing.export then say how many, as do this reply's warnings when no sheet could take them."
```

Native metadata comparison only; runtime compatibility is not verified.
