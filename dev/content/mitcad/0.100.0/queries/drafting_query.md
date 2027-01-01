{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_query",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_query.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_query.json)

2D drafting \> Model space and paper spaces \> \`drafting\_query\`

## Native reference text

#### `drafting_query`

```json
{"query": "drafting_query", "drawing": "D1", "window": [[0, 0], [100, 50]]}
```

- The space's `entities` inside the window (two opposite corners), in
  draw order; with `"crossing": true` also those the window crosses.
- Filters and pages: `types` (DXF types, `["LINE",
  "ARC"]`, without case) and `layer` (by name or handle; refused in words
  for a layer the drawing lacks) keep only those; `offset` (from 0) and
  `limit` give a page of what matches. With any of them the answer also
  has `total` (how many match) and `offset`. MCP's `model_query` gives
  at most 500 entities unless `limit` is given ([Drafting by agents and mitcad-cli](#drafting-by-agents-and-mitcad-cli)).

Code: `core/model/src/drawing/drafting_def.rs` (`DrawingDrafting`, the
sheet items' bridge, `viewport_projection`),
`core/model-api/src/drafting.rs`, `core/model/src/file/` (the chunk
files), `core/vcs/src/commit.rs` and `store.rs` (versions). Tests:
`core/model-tests/api/src/drafting_4734_tests.rs`,
`core/model/src/drawing/drafting_def.rs` (its tests), the drawing tests
of `core/model-tests/drawing-views/src/feature_tests.rs`, and
`core/vcs/src/tests/drafting_4734.rs`; the UI test
`tools/ui-scripts/drafting-sheet-upgrade.mitcad-ui` on Linux, Windows and
macOS (a sheet of before and a sheet drawn now, the line and the arc
drawn where they lie in both pictures, the pictures the same).
