{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "cell_grid",
  "type": "reference",
  "url": "/mitcad/0.79.0/features/cell_grid.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.79.0/features/cell_grid.json)

Cell Grid

## Native reference text

## Cell Grid

```json
{"type": "cell_grid", "profiles": [{"sketch": "F2", "region": "r{c1[c4,c2],c2[c1,c3],c3[c2,c4],c4[c3,c1]}"}],
 "size": "8 mm", "web": "2 mm", "depth": "4 mm"}
{"type": "cell_grid", "profiles": [{"sketch": "F2", "region": "r{c5}"}], "shape": "polygon", "sides": 8,
 "rows": "square", "size": 6, "web": 1.5, "through_all": true, "direction": "symmetric",
 "angle": "15 deg", "anchor": {"sketch": "F2", "point": "p9"}, "clip": "snap", "margin": 1,
 "targets": ["F1.b0"]}
```

Vents, grilles and lightening patterns in one feature (mitcad#2238): the
closed profiles of a sketch filled with cells of one shape, a size and a
web between them, kept out of the keep-outs, and cut out of the bodies in
one operation. The application's command is Cell Grid in SOLID › Create,
after Hole ([app/COMMANDS.md](../../../app/COMMANDS.md#cell-grid)).

- **The field**: `profiles`, regions of one sketch (a planar one: a sketch
  on a curved face is refused as in Revolve). Their distinct loops nest: a
  point is in the field when an odd number of them encloses it, so an
  outer loop is a field, a loop inside it a keep-out (a region's hole, a
  boss, a screw hole, a label) and a loop inside that a field again. A
  region and the region filling its hole picked together are the same
  field as the first alone (the hole's loop and the filling region's
  outline are one loop). Lines are exact; arcs, circles, ellipses and
  splines are followed within 0.0001 mm, every clearance measured with
  the curve's bulge past its chord, so that a cell never comes closer
  than asked.
- **The cells**: `shape` `hexagon` (the default), `square`, `triangle`,
  `circle` or `polygon` (`sides`, a whole number from 3 to 64, default
  8), each of inscribed diameter `size` (at least 0.001 mm), `web` (at
  least 0.001 mm) between neighbours. The lattice, `p = size + web`: cell
  `(i, j)` at `(i p sqrt(3) / 2, i p / 2 + j p)` for hexagons (a flat top
  at angle 0) and for circles and polygons in `rows: staggered` (the
  default), at `(i p, j p)` for squares and for `rows: square`; triangles
  of `t = size / 2 + web / 2` at `(i sqrt(3) t, 3 j t)`, pointing down and
  `t` higher where `i + j` is odd. A polygon (a flat side at the bottom)
  has as its pitch its width across each neighbour's direction plus the
  web, so that neighbours keep the web. The lattice is turned by `angle`
  about the `anchor` and placed with cell `(0, 0)`'s centre on it:
  `anchor` is a point (a sketch point, a vertex, a construction point, a
  fixed point) projected onto the sketch plane, the sketch's origin by
  default. Two fields with the same anchor, angle, shape, size and web
  share one lattice, so a grid split over two parts lines up.
- **Edge cells** (`clip`): `whole` (the default) keeps the cells inside
  the field, each at least `margin` (default 0, not negative) from every
  edge of the field and its keep-outs; `snap` makes a cell an edge
  crosses the largest piece of it cut along the cell's own lines that
  fits as a whole cell does (a hexagon: the 5/6 left by a corner cut
  between every second corner, a half between opposite corners, or a
  corner triangle; a square: a half across its middle or a diagonal
  half; triangles, circles and polygons have none, so their edge cells
  are left out); `free` trims a cell an edge crosses to the field as
  drawn (the cells' tool intersected with the field's prism), leaving out
  a piece smaller than 1% of a cell, and keeps no margin (a margin with
  `free` is refused).
- **The cut**: `depth` (> 0) or `through_all` (through every target,
  from the cells' box); `direction` `negative` (the default: against the
  sketch normal, into the body a sketch on its face lies on), `positive`
  or `symmetric` (the depth to each side). `targets`: the bodies cut;
  none: every body the cells reach. All cells are swept as one extrusion
  of their outlines, the tool, and the targets are cut once
  (`base::apply_tool`): the bodies keep their ids and the input shapes
  are not changed. A listed target the cells do not reach is a warning
  (`the cells do not reach body F4.b0`).
- **Names**: side `k` of cell `(i, j)` is swept from curve `c<n>`, `n =
  2^30 + k + 128 (2048 I + J)` with `I = (i + 1024) mod 2048` and `J =
  (j + 1024) mod 2048`; the line a snapped piece is cut along is side
  100. A cell's faces are `<feature>:side(c<n>[c<before>,c<after>])`
  (a circle's `<feature>:side(c<n>)`), its floor `<feature>:end(r{…})`;
  a fillet on a cell's edge follows edits that keep the cell (a larger
  plate, a larger field). Cell `(0, 0)`'s side 0 of a hexagon:
  `F3:side(c1342308352[c1342308357,c1342308353])`. A trimmed cell's
  faces along the field's edges are the field's prism's,
  `<feature>:side(c1[c4,c2])`.
- **The count**: at most 250 cells; more are refused with the count
  (`the grid has 265 cells, more than the 250 one Cell Grid cuts: use
  larger cells or a smaller field`; a field that would hold over 1000 by
  its area: `the grid would have about 3079 cells, …`). The preview's
  and the feature's remark (`remarks`, the panel's message) gives the
  count and the open area: `61 cells, open area 3380.96 mm² (56.3% of the
  field)`, `81 cells (61 whole, 20 snapped), …`, `85 cells (61 whole, 24
  trimmed), …`.
- **Refusals in words**: `the web between cells must be greater than
  zero, got 0`, `the cell size must be at least 0.001 mm, got …`, `a
  polygon cell has 3 to 64 sides, a whole number, got 2.5`, `the cells'
  depth must be greater than zero, got -1`, `the margin must not be
  negative, got …`, `no cell of size 70 mm fits in the field: use smaller
  cells, a thinner web or margin, or trimmed edge cells`, `the field's
  loop is not closed: c2[c1,c3] and c3[c2,c4] lie 0.5 mm apart`, `the
  profiles enclose no area to fill with cells`.

Values are parameters: `size`, `web`, `depth`, `angle`, `margin` and
`sides` (unitless). The planning is a pure function in Rust without the
kernel (`core/model/src/features/cell_grid/plan.rs`, `plan`, unit-tested
on its own in `plan_tests.rs`); the feature is
`core/model/src/features/cell_grid.rs`. The `.solidcraft` import maps the
file's cell grids to it (`core/import-solidcraft/docs/solidcraft.md`).

Tests: `core/model/src/features/cell_grid/plan_tests.rs` (a 100 x 60
rectangle of hexagons of size 8 and web 2: 61 whole, 81 snapped and 85
trimmed cells; a circle keep-out with a margin; two fields on one
lattice; each shape's area by its formula; the refusals),
`core/model-tests/features-surface/src/cell_grid_tests.rs` (mock kernel:
one sweep and one cut, the faces' names, both ways, symmetric and
through all, snapped and trimmed cells, a fillet on a cell's edge through
edits of the plate and the field, a target not reached, the refusals),
`tools/cli/tests/cell_grid.json` (ctest `cli.cell_grid`, OCCT: the
volumes removed equal the cells' area times the depth within 1e-6
relative, whole, snapped, trimmed, through all, circles, a circle
keep-out, a fillet on a cell's edge through a longer plate),
`core/import-solidcraft/src/tests.rs` (`cell_grids_come_in`) with
`core/solidcraft/tests/designs/cell-grid.solidcraft.json`, and the UI
test `tools/ui-scripts/cell-grid.mitcad-ui` (`tools/ui-cell-grid-test.sh`,
`app.ui-windows-cell-grid`, `app.ui-macos-cell-grid`).
