{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_view",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_view.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_view.json)

2D drafting \> The drafting view \> \`drafting\_view\`

## Native reference text

#### `drafting_view`

```json
{"query": "drafting_view", "drawing": "D1", "window": [[0, 0], [400, 300]],
 "pixel": 0.5, "view_height": 300, "known": ["17", "18"]}
```

- `drawing`: by id or name. `sheet` (from 0) gives that sheet's paper
  space, left out the model space; `sheet` with `view` (a model space
  viewport's id on it) gives the model space as that viewport shows it:
  its window (unless `window` is given), its scale for `$PSLTSCALE` and
  its frozen layers; drawn faded while a block or an external reference
  is edited in place in that sheet's paper space.
- `window`: two opposite corners in the space's units; only the chunks
  it meets are looked at (the space's spatial index), and only what it
  covers is drawn.
- `pixel`: a pixel's size in the space's units; curves are drawn as
  segments within half of it, and an entity smaller than it is left out
  (`culled`), a point never.
- `view_height`: the height a point's size in percent (`$PDSIZE` below
  0) is of; left out, the window's.
- `known`: the tokens of the tiles the asker holds; their tiles are left
  out of the answer.
- Drawn as the drawing's header has it: dash lengths by `$LTSCALE`, the
  entity's own scale and `$CELTSCALE`, in a viewport by its scale when
  `$PSLTSCALE` is on, in the model space by the annotation scale
  (`$CANNOSCALE`) when `$MSLTSCALE` is on; a pattern finer than the
  pixel drawn as a continuous line; points by `$PDMODE` and `$PDSIZE`;
  line weights only with `$LWDISPLAY`. Colors, line types and line
  weights by layer and by block resolved; block references, dimensions
  (their blocks), hatches (filled, or their pattern lines clipped to
  their boundary and the window; filled too where the lines lie closer
  than a pixel and a half), texts (as runs), construction lines clipped to the
  window. A sheet's own items (the sheet's sketch) are left to the
  `drawing` query.
- Answer: `drawing`, `units` (the drawing's `DrawingUnits`), `style` (a
  key of the header and tables the tiles were drawn with: when it
  changes, every tile is to be asked for again), `chunks` (the tokens of
  the chunks the window meets, in draw order), `tiles` (those not in
  `known`: `token`, `position`, `entities` drawn, `groups` by pen:
  `color` `#rrggbb` or none for the view's ink, `weight` in millimeters
  with `$LWDISPLAY`, `alpha`, `lines` as flat `[x0, y0, x1, y1, …]`
  polylines, `fills` as lists of rings (even-odd), `bands`, the areas
  polylines' widths cover, as lists of overlapping rings (filled by the
  nonzero rule), `dots`, `texts` with `at`,
  `height`, `rotation`, `width`, `text`, and `wipeouts`), `shown`,
  `culled`, `extents` of the whole space; for a viewport `viewport`:
  `window`, `middle`, `place` on the sheet, `scale` (sheet
  millimeters per unit) and `rotation` (the view's turn, degrees
  counter-clockwise): a model point p lies on the sheet at
  `place + (p - middle) * scale`, turned by `rotation` about `place`;
  the tiles are the model space's, not turned; `locked`: whether the
  view's frame `VIEWPORT` has Display Locked, as `drafting_add_viewport`
  and `drafting_edit_viewport` answer it.

The `drawing` query's `"drafting_drawn": true` leaves the lines of model
space viewports out of the sheet's answer (their groups come with no
items and `"drafting": true`): the application draws them from
`drafting_view`, and a model space edit leaves the sheet's answer as it
was.

The drafting command line's **Zoom** (`Z`) and **Pan** (`P`) are
transparent: typed during another command (`Z`, `'zoom`) they run and the
command goes on. They change no drawing; their last response carries
`view`, what the view is to do: `{"change": "window", "min": […], "max":
[…]}`, `{"change": "extents"}`, `{"change": "scale", "factor": 2}` (Zoom's
In; Out 0.5), `{"change": "previous"}` or `{"change": "pan", "by": [dx,
dy]}` (what is shown moves by it).

Code: `core/drafting/src/render.rs` (the renderer),
`core/drafting/src/command/view_cmds.rs`,
`core/model-api/src/drafting_view.rs`. Tests: `core/drafting/src/render/tests.rs`
(line type scales, PSLTSCALE and MSLTSCALE, patterns, points, line
weights, colors, windows and culling, an edit's one tile, 100 000
lines), `core/model-tests/api/src/drafting_view_4737_tests.rs` (tiles
and `known`, an edit's one tile, dashes by `$LTSCALE` and in a viewport
with `$PSLTSCALE` on and off, `drafting_drawn`),
`core/model-tests/api/src/drafting_view_locked_5826_tests.rs` (a
viewport's `locked` set, cleared, undone and redone), the UI test
`tools/ui-scripts/drafting-viewport-model-tab-5814.mitcad-ui` on Linux,
Windows and macOS (the view's panel's Display Locked note).


### Drawing sketches > Editing overlays of a drawing sketch

The `drawing_sketch` query also answers what an open sketch's editing
overlays draw, in sheet millimetres. Everything is mapped
through the view's map and the sketch's turn point by point, so it lies
right at every view scale and turn:

- `marks`, in the same form as the `constraints` of `drafting_view`
  ([2D drafting](drafting.md)): `symbols` (each active constraint's
  `kind` as the sketch names it, beside each item it holds: a point,
  a line's or an arc's middle, a circle's rim at 45°; a coincidence at its
  point only; `state` `redundant` or `conflicting`), `dynamic` (each
  active dimension: `constraint` and `name` its id, `kind`, `expression`
  the driving value as written or what a driven one measures, `text` its
  label, `driven`, `text_at` where its value was placed, and `shape`:
  `linear {a, b, angle}` for lengths and distances, `angular {center,
  start, sweep, reach}` for angles, arc lengths and arc angles, `round
  {center, radius, diameter}` for radii and diameters; other kinds are
  not drawn), `fully_constrained` (the outlines of the sketch's own fully
  constrained curves, flat `x0, y0, x1, y1, …`), `fully`, `groups` and
  `unmet` (1 when the sketch does not solve, with no marks).

#### 2D drafting > Selection and grips > `drafting_selection`

- Answer: `drawing`, `count`, `handles`, `previous`, `selecting`;
  `grips` (`handle`, `at`, `kind`: `end`, `mid`, `center`, `quadrant`,
  `vertex`, `control`, `insertion`, and a dimension's `definition` and
  `text`) when at most 100 entities are
  selected; with `window` and `pixel`, the `highlight` of the selected
  entities the window shows as `drafting_view` draws them (`lines`,
  `fills`, `bands`, `dots`, `texts`, in one group: the view paints it in
  its selection color; a wide polyline with the line along its middle
  too), how many it `drawn` (at most 10 000) and `more` when
  some were left out.

## 2D drafting: a long multiline text panned

`drafting_view` leaves a text's runs that lie wholly outside the window
(their box grown by their height and slant) out of its tile, so a long
text's tile holds what the window shows of it; a text that meets the
window keeps every run that meets it.

- The `drafting_view` answer carries `laid_out`: how many multiline
  texts it laid out (those found kept not counted); a view that only
  draws texts drawn before answers 0. `layouts_made` counts them on the
  calling thread.

### 2D drafting: live previews of the running command > `drafting_preview`

- `drawing`, `sheet` (its paper space), `view` (a model space viewport
  of the sheet: the model space) as `drafting_view`; the preview is made
  only when the command line runs a command on that space and nothing
  else changed the design since its last input.

- `window`, `pixel`, `view_height` (optional) as `drafting_view`: what
  the preview draws is drawn as the view draws it, in the space's
  coordinates; entities outside the window are counted, not drawn.

## 2D drafting: the model space on a sheet

A **model space viewport** is a base view of a sheet that shows a window
of the drawing's model space at a scale: its subject is `model_space`
(`window`, `scale`, `frozen_layers`; `drafting_viewport_layers` above
freezes layers in it). A DXF or DWG file's layout viewports are read as
such views; these commands make and change them. The **scale** is the
sheet's ratio, sheet millimetres per model millimetre (`0.1` is 1:10,
`2` is 2:1), as the view keeps it; the view's **frame** on the sheet is
its window times the scale and the drawing's millimetres per unit (1 in
a millimetre drawing, 25.4 in an inch one), about its **place** (the
frame's middle, sheet millimetres). A model point `p` lies on the sheet
at `place + (p - middle) × scale × mm per unit`, `middle` the window's
middle (`drafting_view`'s `viewport` gives the last factor as its
`scale`), in a view turned on the sheet (below) turned about `place`.

### 2D drafting: the model space on a sheet > `drafting_edit_viewport`

- `show_frame` (Show Frame): `false` hides the frame's
  outline, `true` shows it again; the view keeps it as its subject's
  `hide_frame` (`true`, left out when shown), saved with it. A hidden
  frame's `VIEWPORT` stays, on its layer: `drafting_view` of the sheet
  leaves it out (its `style` names the hidden frames, so that an asker
  holding the sheet's tiles asks again), as do prints and PDF and SVG
  files; `drafting_export_dxf` writes it on the layer `Defpoints`, which
  is not plotted (added to the file, not to the drawing, when the
  drawing has none), and a file read back shows it, on that layer. Alone
  it is one undo step of its own, `Hide Model Space View Frame` or `Show
  Model Space View Frame`, and nothing when it is as given; a display
  locked allows it.

## 2D drafting: details of a model space view

`add_drawing_view` with `type` `detail` takes a model space viewport, or a
detail of one, as its `parent`:

- When the viewport's window or scale, or the drawing's unit, changes, the
  circle moves and grows with what it is round, so the detail goes on
  enlarging the same place of the model space. When the viewport is turned,
  the circle turns with it and the detail's drafting too (`rotation` in its
  `drafting_view` answer); the detail itself takes no `rotation`.

- The `drawing` query gives such a detail `"model_space": true`, and its
  `box` is its circle's. `drafting_view` with its `view` answers as for a
  viewport, `viewport` with a `circle` as well: `center` and `radius` in
  the drawing's unit, inside `window`.
