{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "drafting_extents",
  "type": "reference",
  "url": "/mitcad/0.98.0/queries/drafting_extents.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.98.0/queries/drafting_extents.json)

2D drafting: the model space on a sheet \> \`drafting\_extents\` query

## Native reference text

### `drafting_extents` query

```json
{"query": "drafting_extents", "drawing": "D1"}
{"query": "drafting_extents", "drawing": "D1", "sheet": 0}
```

`extents`: two corners round what the model space's entities take (the
drawing's unit), or with `sheet` (from 0) its paper space's (sheet
millimetres); `null` for an empty space (or one of only infinite lines).
For Plot to Sheet's Extents and a Model Space View centred on the model.

Code: `core/model-api/src/drafting_viewports.rs`,
`core/model-api/src/drafting_dxf.rs` (`model_space_view`,
`write_options`), `core/drafting/src/dxf/viewports.rs`,
`core/model/src/drawing/model_space_look.rs` (the map between the model
space and the sheet), `core/mcp/src/schemas/drafting_viewports.rs`. Tests:
`core/model-tests/api/src/drafting_viewport_5584_tests.rs`,
`core/model-tests/drawing/src/turned_model_space_view_6837_tests.rs`,
`tools/cli/tests/drafting_viewport_5584.json`.
