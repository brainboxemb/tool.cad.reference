{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_viewport_curve",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_viewport_curve.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_viewport_curve.json)

Drawing sketches on a model space view \> \`drafting\_viewport\_curve\` query

## Native reference text

### `drafting_viewport_curve` query

The drafted line, arc, circle or polyline segment a click on a model space
view picks, as `project` takes it, for a pointer over the sheet:

```json
{"query": "drafting_viewport_curve", "drawing": "D1", "view": 1, "at": [175, 170]}
```

Its answer for a line of a block reference:

```json
{"drawing": "D1", "sheet": 0, "view": 1,
 "drafted": {"entity": "2F", "references": [{"reference": "3A"}]},
 "seen": "line", "items": [{"line": [[160, 170], [190, 170]]}]}
```

- `at`: the click, sheet millimetres; `reach`: how far from it a curve is
  taken, paper millimetres (3 when left out).
- `drafted`: what names it, null with nothing there (then no `seen` and no
  `items`). `seen`: `line`, `arc` or `circle`. `items`: the curve on the
  sheet, as `drawing_pick` marks an edge.
- Refused for a view that shows no 2D drafting.

Code: `core/drafting/src/drafted_curves.rs` (what counts, and finding an
item again), `core/model/src/drawing/view_drafting_def.rs` (in the view's
coordinates), `core/model-api/src/drawing_sketches.rs`,
`core/model-api/src/drafting_viewport_curve.rs`. Tests:
`core/model-tests/drawing/src/drawing_sketch_6831_tests.rs` and
`core/drafting/src/drafted_curves/tests.rs`. The application:
[its command note](../../../../app/command-notes/drawing-sketch-model-space.md).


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
