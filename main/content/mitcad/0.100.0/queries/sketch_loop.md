{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "sketch_loop",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/sketch_loop.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/sketch_loop.json)

Sketch-wide behaviour \> The closed loop of a sketch curve

## Native reference text

### The closed loop of a sketch curve

`{"query": "sketch_loop", "sketch": "F1", "curve": "c3"}`
(`core/model-api/src/sketch_loop.rs`, `mitcad_model::sketch::loops`)
answers `{"curves": ["c3", "c6", "c8", "c10"]}`: the curves of the
smallest closed loop the curve bounds, each once, in the loop's order;
what a double-click on the curve selects in the app (app/COMMANDS.md,
"Chain selection by a double-click"). The curves of the picked one's
kind (construction or not; never both, the sketch's axes and texts left
out) are arranged as profile regions are (`core/sketch/src/regions.rs`):
cut at their crossings, dangling and bridging pieces dropped. Of the
regions whose outer loop runs along the curve, the one whose outer loop
encloses the least area (its holes counted in) gives the loop, so it
passes points where more than two curves meet: on a rectangle with a
line leaving one corner, a side gives the four sides. `curves` is empty
when the curve bounds no loop (that line, an open polyline), and for a
point or an id the sketch's curves lack. The geometry is the `sketch`
query's: the last evaluation's solve, else solved by the query, linked
projections where their sources are; a sketch that does not solve is an
error.

Tests: `core/sketch/src/loops.rs` (a rectangle with a line leaving a
corner, an open polyline, a side two rectangles share, a loop with a
large hole beside a smaller one, a lone circle) and
`core/model-tests/sketch-points/src/sketch_loop_1541_tests.rs` (the query,
with a construction line that closes a triangle with normal sides).
