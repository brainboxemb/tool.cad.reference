{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sheet_flange_corners",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/sheet_flange_corners.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/sheet_flange_corners.json)

Queries \> sheet\_flange\_corners

## Native reference text

### sheet_flange_corners

The corners a flange on several edges would have, for the Flange panel's
per-corner Miter and Corner Shape ([sheet_flange](#sheet_flange), several
edges).

```json
{"query": "sheet_flange_corners","body":"F3.b0",
 "edges":[{"panel":{"feature":"F3","slot":0},"curve":{"type":"sketch","sketch":"F2","segment":"c1[c4,c2]"}},
          {"panel":{"feature":"F3","slot":0},"curve":{"type":"sketch","sketch":"F2","segment":"c2[c1,c3]"}}]}
```

`edges` are the boundaries as the definition gives them (`boundary`, then
`boundaries`), on the sheet at the timeline marker. The answer is `{"body":
…, "corners": [{"edges": [0, 1], "at": [x, y, z]}, …]}`: each pair of the
edges that meet, by their indices, and the corner's point (the middle of
the two ends on the front surface; across a recorded corner gap, where the
two edges' lines come closest). Edges that meet none of the others have no
corner, nor have edges of one face that run on from each other in one
line: their run is one edge, named by its first index, and
its ends meet the others; more than two edges at one corner are refused in words (`More than
two of the flange's edges meet at one corner; …`). The panel takes a picked
corner (an edge or a vertex) as the corner nearest the pick. Tests:
`cli.sheet_flange_edges_existing`, the model's `sheet_edges_tests.rs` (the
corners found).


#### Feature definitions > sheet_flange > Flange: several edges

Code: `corners`, `apart`, `mitred` in
`core/model/src/sheet/folded/flange_edges.rs`. Tests: CLI
`cli.sheet_flange_edges` (the box Inside and Outside at gaps 0 and 1,
turned up and down, the earlier edge running past, Flat Pattern areas,
refusals; two opposite edges of a 40 x 30 face: two walls, the volume and
flat area of two single flanges), `cli.sheet_flange_edges_gap` (two lips on
opposite walls of a tray), `cli.sheet_flange_edges_bend` (flanges on the
sides of a face and of an inclined wall that a bend joins: walls in one
plane mitred on the bend's bisecting line; gap 0 refused),
`cli.sheet_flange_edges_existing` (a flange on the inclined wall's side
meeting a plain flange on the face's side across the bend, 1 mm short of it
with the volume and the measured gap, the existing wall uncut, gap 0
refused; the `sheet_flange_corners` query),
`cli.sheet_flange_edges_line` (a side split by a Face joined in the
panel's plane: one wall along it with the volume and flat area of a whole
edge's, a real corner at its end with its gap, the same for a Contour
Flange; unit tests in `flange_edges_line_5746_tests.rs`); the
model's `sheet_edges_tests.rs` (the places of a corner refusal, the corners
found) and unit tests
`without_a_recorded_gap_or_across_panels_that_are_no_neighbours_edges_are_apart`,
`three_edges_at_one_corner_are_refused_with_their_walls_and_the_corner`.

### Queries > sheet_reference

- On a sheet a feature took away (`invalid`), a pick that cannot be answered
  is refused with that feature and why (`this body is no longer sheet metal:
  Extrude1 changed it …`), not as a wall that is not its own; so are
  `sheet_seam` and `sheet_flange_corners`.
