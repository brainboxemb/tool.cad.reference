{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "drawing_corners",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/drawing_corners.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/drawing_corners.json)

Picks on drawing views \> The corners a sheet shows

## Upstream example (not replay-verified)

```json
{
  "drawing": "D1",
  "query": "drawing_corners",
  "sheet": 0
}
```

## Native reference text

Picks on drawing views > The corners a sheet shows

| Query | Fields | Result |
|---|---|---|
| `drawing_corners` | `drawing`, `sheet` (0) | `views`: for each drawn view of the sheet its `view` and `points` (sheet mm), the ends of its edges that a click picks (`"point": "start"` or `"end"`, the same candidates as `drawing_pick`'s; on a section the ends of its cut lines' pieces too) that lie on a line the view draws as visible and that the view sees (inside a detail's circle, outside a break), each place once; a view the model could not draw is left out |

### Detail views > Edges a detail's circle cuts

- **Where the circle cuts an edge is a point.** A pick `{"body", "edge",
  "point": "detail_start"}` is where a straight edge, an arc or a circle
  first enters the detail's circle along it from its start;
  `"detail_end"` where it last leaves it before its end. Each is found
  again on every draw from the edge and the circle, so it follows the
  model and a moved or resized circle. Where the circle does not cut the
  edge on that side because that end lies inside it (a circle grown past
  it), the pick is that end, as `start` or `end`, and its annotation is
  not broken; only an edge with no piece inside the circle is refused
  (`the edge lies outside the detail's circle`). A click is offered only
  real cuts. `drawing_pick` offers them to a click as the ends of edges are
  (a point wins over an edge near it), the pick list names them *Detail
  boundary point of Body1*, and `drawing_corners` lists them with the
  ends. Off a detail (`only a detail view's circle cuts an edge`) and on
  anything but an edge picked alone (`where a detail's circle cuts an edge
  is picked by the edge alone`) they are refused. A free-form edge has
  none: its pick is its chord.

### Picks on drawing views > The corners a sheet shows

The application draws them as dots while its Preferences › Display ›
*Always show corners in drawings* is on; they are never written to a file,
an export or a print. Class: the model's. When the view's picks are not
worked out yet, `drawing_corners` works them out (and the trace prints
their build, [Picks kept between picks](#picks-kept-between-picks)).
Tests: `core/model-tests/drawing-views/src/chosen_dimension_tests.rs`
(`the_corners_of_a_view_are_its_visible_edge_ends`),
`tools/ui-drawing-corners-test.sh`, `app.ui-windows-drawing-corners`
(`tools/ui-windows-drawing-corners-test.ps1`).

### Picks on drawing views > Picks kept between picks

Code: `core/model-api/src/drawing_annotations/pick_cache.rs` (the cache,
`lines_near`, `bodies_reaching`), `core/model-api/src/drawing_annotations.rs`
(`NearLines`). Tests: `drawing-views/src/pick_reuse_4888_tests.rs` (picks
and projections the same when kept), `drawing-views/src/pick_build_cancel_5041_tests.rs`,
`near_lines_tests::long_lines_are_found_where_they_pass_not_measured_always`
(`drawing_annotations.rs`),
`bodies_reaching_tests::only_the_bodies_near_a_point_asked_about_are_chosen`
(`pick_cache.rs`), `cli.drawing_pick_reuse_reported` (a reported design:
a hover asked again within its 1 s limit; it prints the build's lines of
the view when `drawing_corners` works it out, the trace lines of the first
hover at each corner and the slowest first pick) and
`ui-drawing-pick-at-once-reported` (Linux, the reported design: Balloon
and Dimension each started and an edge of the exploded view clicked at
once, with the hang watchdog at its 5 s; [app/COMMANDS.md](../../../../app/COMMANDS.md#an-annotation-tools-first-click-on-a-large-view-at-once-mitcad5262)).

### Annotations on drawing views > Picks on drawing views

A pick may also be:

- **Where a detail's circle cuts an edge** (`"point": "detail_start"` or
  `"detail_end"`): where a straight edge, an arc or a circle first enters
  the detail's circle along it from its start, or last leaves it before
  its end, found again on every draw from the edge and the circle, so it
  follows the model and a moved or resized circle. Where that end of the
  edge has come to lie inside the circle the pick is that end, as `start`
  or `end`, and its annotation is not broken. Off a detail (`only a detail
  view's circle cuts an edge`) and on anything but an edge picked alone
  (`where a detail's circle cuts an edge is picked by the edge alone`)
  they are refused; a free-form edge has none (its pick is its chord).
  Only real cuts are offered: `drawing_pick` offers them to a click as
  edges' ends are (a point wins over an edge near it), the pick list
  names them *Detail boundary point of Body1*, and `drawing_corners`
  lists them.

### Drawing annotations' commands and queries > `drawing_pick`

A hidden view is not found without `view`. The `drawing_corners` query
lists the points a click picks on each view ([Corners and centre lines on
drawing views](drawing-views.md#the-corners-a-sheet-shows)).
