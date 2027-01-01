{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "cut_sheet",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/cut_sheet.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/cut_sheet.json)

Cut sheets

## Upstream example (not replay-verified)

```json
{
  "drawing": "CutSheet1",
  "geometry": false,
  "query": "cut_sheet"
}
```

## Native reference text

Cut sheets

| Query | Fields | Result |
|---|---|---|
| `cut_sheet` | `drawing`, `geometry` (true) | the cut sheet and its parts ([below](#the-cut_sheet-query)) |

### Commands > nest_cut_sheet

The answer: `drawing`, `sheets` (this one first, then the further ones, each
`{"drawing", "name", "parts", "used"}`: how many parts it has and how much of
it they cover, 0 to 1) and all their `warnings`. One undo step, "Nest the
components of CutSheet1". What the layout was nested with is kept, and `cut_sheet`
says when it is [out of date](manufacturing.md#a-cut-sheets-lengths). A layout
saved in a design stays as it is until it is nested again.

### Insert Sheet Parts > sheet_fold: along a curved line

A chain whose curves are all on one straight line is an ordinary fold along
that line. With an arc in it the fold is a crease:

- **Flat outputs.** The [flat_pattern](#flat_pattern) is the drawn blank. Its
  one bend has `crease`, the line's pieces on the material (`{"type":"arc",
  "center","radius","start_angle","end_angle"}` and `{"type":"line","start",
  "end"}`), in place of `centerlines`. The die line, the Flat Pattern's DXF
  and a cut sheet draw them as arcs and lines on the crease layers (`CREASE`,
  `CREASE_REVERSE`); the `cut_sheet` query's bend line of an arc has `arc`
  (`center`, `radius`, `start`, `sweep`), a drawing's Flat Pattern view's
  `arc` (`center`, `middle`, on the sheet). The bend order and the bend table
  leave a crease out: they are for a press brake.

## Saw plans: plan_saw_cuts, saw_plan and search_saw_savings

A saw plan is a cut sheet of another kind: rectangular sheet parts cut from
sheets with straight cuts from edge to edge, as a table or panel saw cuts
them. It lies among the drawings (`kind` `cut_sheet`, `saw_plan` true) with a
page for each different sheet. Cut sheets of outlines are laid out as before.

## Drawings in the design

| Query | Fields | Result |
|---|---|---|
| `drawings` | none | the design's drawings and cut sheets, each `drawing`, `name`, `kind` (`drawing` or `cut_sheet`), `component`, `component_name`, `exported`, `sheets`. A drawing's sheet: `name`, `size`, `views` (how many, its linked drawing views too), `frame` and `title_block` (whether its template draws them), `contents` (its views, each `view`, `type`, `parent`, `letter`, `label`, `hidden` and `annotations` (`annotation`, `type`, `hidden`), a base view of a Display State also `display_state` (its name) and `display_state_gone` (true when the design no longer has it), a model space view (a base view of the drawing's 2D model space) `"model_space": true` and `model_space_number` (the application names it Model Space View with that number, not Base View: [Model space view numbers](#model-space-view-numbers)), its linked drawing views with `"type": "linked"`; a view out of date is marked, [Out-of-date views](#out-of-date-views)), `items` (its own items on no view, each `annotation` and `type`: *The sheets' contents* below) and `out_of_date_views`; a cut sheet's one sheet: `name`, `size` (`600 x 300 mm`) and `views` (its parts) |

## Exporting drawings with `model_export`

MCP's `model_export` does not refuse a field given at its schema's
default, or null, where the export does not take it: `labels` false
without `cut_sheet` (a drawing's PDF or SVG with `"labels": false`, as a
client that fills the schema's defaults sends it), `points` true without
`sketch`, and `on_bed` false, `center`, `drop` and `auto_orient` true,
`spacing` 5, `print_colors` and `print_textures` false, `effort` 100, `velocity` 1 for a format
that does not take them; such a field is not passed on (the export takes
the same default). A value that asks for something is refused: `labels`
true without `cut_sheet` (`labels is only accepted with cut_sheet`),
`points` false without `sketch`, a bed field other than its default for a
PDF. Code: `core/ffi/src/mcp.rs` (`export_plan`, `given_field`,
`EXPORT_DEFAULTS`). Tests: `core/mcp/src/export_plan_tests.rs`
(`core.mcp`; the plan is `mitcad_mcp::export_plan`),
`tools/cli/mcp-test.py` (`test_model_save_open_export_and_eof`: a
drawing's PDF with the defaults filled in, `labels` true refused).

## Cut sheets

Classes: the commands but `export_cut_sheet` and `post_cut_sheet` and the
queries are the model's; `export_cut_sheet` and `post_cut_sheet` write a
file (`classes.rs`). MCP's `model_export` takes `cut_sheet` (and
`labels`) to write one as DXF or SVG.

### Cut sheets > The `cut_sheet` query

`cut_sheet` (`drawing`, `geometry` (true)) gives `drawing`, `name`,
`component`, `component_name`, `kind`, `width`, `height` (of the material,
an offcut's box), `warnings`, `kerf`, `kerf_from_rules` and `kerf_notes`
([above](#kerf-compensation-on-cut-sheets)), `grain`, `offcut` and
`sheet_size` (with an offcut: the further sheets' size), `spacing` and
`edge` (as it was asked to be nested; left out when never given),
`expressions` (the lengths of `width`, `height`, `kerf`, `spacing` and
`edge` that are expressions, as typed), `used` (how much of the material
the parts cover, 0 to 1), `nested` (whether it is known what the layout was
nested with), `out_of_date` (why it is out of date, in words;
[below](#a-cut-sheets-lengths)), `counts` (each body, occurrence and face once: `body`, `name`, `face`,
`occurrence`, `count`, `parts`) and `parts`: `id`, `body`, `body_name`,
`occurrence`, `face` (the face it is seen along), `own_face` (chosen
rather than the largest), `faces` (the body's planar faces with their
`area`, mm²), `place`, `rotation`, `grain`, `kerf` (mm) and `size` (its outline's box
before it is turned), `box` (on the sheet; a 30 mm box about its place when it is not
worked out), `outer` and `inner` (its loops), `missing`, `error`,
`off_sheet`, `overlaps` (the parts it overlaps), a flat part's `flat` and
`bends` (their count), and with `geometry`:

- `loops` on the sheet: `{"outer", "pieces"}`, the pieces end to end with
  the material on their left (outer boundaries counter-clockwise, inner
  loops clockwise): `{"line": [a, b]}`, `{"arc": {"center", "radius",
  "start", "sweep"}}` (radians; a positive sweep counter-clockwise, a
  whole circle ±2 pi), `{"polyline": points}`, `{"spline": {"degree",
  "knots", "poles", "weights"}}` (from the piece's start to its end;
  `weights` empty when not rational);

- `splines`: the B-splines of its outline on the sheet, as the pieces'
  `spline`;

- a flat part's `bend_lines` (`[{"line": [a, b], "up"}]` on the sheet);

- `cut_lines` (`[{"line": [a, b], "length"}]` on the sheet: a kerf bend's
  slits, the tears and straight Cut marks).

The `drawing` query of a cut sheet draws it for the application: its
`kind` (`cut_sheet`), one sheet of the material's `width` and `height`
whose `views` are the parts (`type` `part`, `id`, `place`, `rotation`,
`label` (the body's name), `box`, `broken` and `error` when it is not
worked out, and the query's fields of a part), its `warnings`, the
material's, the kerf's and the nesting's fields of the `cut_sheet` query,
the torch's settings as `cutting`, and with `geometry` its `groups`: a
`view` group `part-<id>` of each part's outline (pen `thick`) and a
`view-label` group of its name. With `cutting_paths` (false) it adds the
[cutting paths](#cutting-a-cut-sheet-with-a-plasma-torch).
