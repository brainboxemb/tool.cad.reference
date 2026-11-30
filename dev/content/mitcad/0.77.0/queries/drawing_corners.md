{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "drawing_corners",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/drawing_corners.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/drawing_corners.json)

Corners and centre lines on drawing views

## Native reference text

## Corners and centre lines on drawing views

**A corner to a centre line.** A click on a line of a centre mark that
a view draws (its automatic centre marks while `center_marks` is on, a
`center_mark` annotation's mark, or a `center_pattern`'s radial line
through one of its circles, mitcad#1693), within 3 mm of
paper and with no edge or point within reach, picks the centre of that
mark's circle or arc (`"point": "center"` of its edge), for
`drawing_pick` (`want` `any` or `point`) and for a command's picks given
as sheet points. `drawing_pick` then answers `"seen": "point"`,
`"center_line": true` and `items` with the mark's line first, then the
centre (`{"point"}`). A corner and such a centre make a `linear`
dimension (*Dimensions chosen by their picks*), in either order: placed
above or below them `horizontal`, beside them `vertical`, so that it
measures from the corner to the mark's vertical or horizontal line. A
click away from a drawn mark picks nothing there, as before (a circle
without a mark keeps its rim and centre picks only); a round face seen
from the side is picked on its axis, its centreline, as before.

**The corners a sheet shows.** The `drawing_corners` query (`drawing`,
`sheet` (0)) gives `views`: for each drawn view of the sheet its `view`
and `points` (sheet mm), the ends of its edges that a click picks
(`"point": "start"` or `"end"`, the same candidates as `drawing_pick`'s;
on a section the ends of its cut lines' pieces too, mitcad#1361) that lie on a line the view draws as visible and that the view sees
(inside a detail's circle, outside a break), each place once. A view
the model could not draw is left out. The application draws them as
dots while its Preferences › Display › *Always show corners in drawings*
is on; they are never written to a file, an export or a print. Class:
the model's.

Tests: `core/model-tests/drawing-views/src/chosen_dimension_tests.rs`
(`a_corner_is_dimensioned_to_a_centre_marks_line`: nothing on a mark's
line before the mark, then the slot's centre with its line in the
hover's items, horizontal and vertical in both orders;
`the_corners_of_a_view_are_its_visible_edge_ends`),
`tools/ui-drawing-corners-test.sh`, `app.ui-windows-drawing-corners`
(`tools/ui-windows-drawing-corners-test.ps1`).
