{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_viewport_snap",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_viewport_snap.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_viewport_snap.json)

Leaders and offsets between a sheet's views \> \`drafting\_viewport\_snap\` query

## Native reference text

### `drafting_viewport_snap` query

```json
{"query": "drafting_viewport_snap", "drawing": "D1", "view": 2, "at": [150, 120]}
```

The point of the drafting a click on a model space view takes, as a
link's point does: the nearest end, middle, centre, quadrant, node,
crossing or insertion point of the drafting it shows (the entities of
block references too, not those on a layer the view freezes) within `aperture` paper millimetres (2 when left
out). Answer: `entity` (the drafted item's handle; a block reference's
own for a point of its block; `null` where nothing is near), `point`
(the model space point, the drawing's unit), `at` (where it is on the
sheet) and `snap` (its object snap). Refused for a view that shows no
drafting.

A model space view is placed by one of its points too: `anchor`
(`{"model": [x, y], "at": [x, y]}`) of `drafting_add_viewport` and
`drafting_edit_viewport` puts that point of the model space on that
sheet point, instead of the view's middle on `place` ([the model space
on a sheet](drafting.md#2d-drafting-the-model-space-on-a-sheet)). It
places once: the view can be moved freely afterwards, unless an offset
holds it.

Code: `core/model-api/src/view_links.rs` (`end_of`, `hold_sheet`,
`lay_out_links`, `LinksBefore`, `DistanceForm`), `core/model/src/drawing/view_link_def.rs`
(`ViewLink`, `LinkEnd`, `item_frame`, `hold_offsets`),
`core/model-api/src/drafting_viewports.rs` (`ViewportAnchor`). Tests:
`core/model/src/drawing/view_link_5816_tests.rs`,
`core/model-tests/drawing/src/view_links_5816_tests.rs`. The
application:
[app/COMMANDS.md](../../../../app/COMMANDS.md#drawings-linked-leaders-offsets-and-plots-placed-by-a-point-mitcad5816).


## Leaders and offsets between a sheet's views

Each point is one of:

- a **point of the drafting** a model space view shows: a drafted item
  of the model space by its handle and its point there
  (`{"view": 2, "entity": "2A", "point": [x, y]}`, the drawing's unit),
  or a click on the view (`{"view": 2, "at": [x, y]}`: the drafting's
  snap point nearest it, as `drafting_viewport_snap` finds it). Block
  references count with the entities of their blocks. The point is kept
  in the item's own frame (a block reference's block, a text's
  insertion point, another item's lower left corner), so that it
  follows the item when it is moved, and a block reference's when it is
  turned or scaled; it must lie inside what the view shows;

## 2D drafting: the model space on a sheet

**Turned** (`edit_drawing_view` with `rotation`, *Rotate 90° Left* and
*Rotate 90° Right*): the view turns about its place, and with it the
drafting it shows, its frame (as wide as it was high), its annotations
and its drawing sketches, on the sheet, in print and in PDF, SVG, DXF and
DWG files; `drafting_viewport_snap`, `drafting_viewport_curve` and linked
leaders and offsets find the drafting where it is drawn. It turns by
quarter turns only, as its frame stays upright; another angle is refused
in words. A turned view of a file saved before its frame turned with it
gets its frame turned when the file is opened.
