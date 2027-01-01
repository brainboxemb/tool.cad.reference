{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "drafting_viewport_fit",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/drafting_viewport_fit.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/drafting_viewport_fit.json)

2D drafting: the model space on a sheet \> \`drafting\_viewport\_fit\` query

## Native reference text

### `drafting_viewport_fit` query

```json
{"query": "drafting_viewport_fit", "drawing": "D1",
 "window": [[0, 0], [200, 100]], "frame": [[20, 20], [400, 277]]}
```

The scale and place a window takes fitted into the frame, as
`drafting_add_viewport`'s `fit` makes it, for a preview of Fit: `scale`,
`place` and `frame` (the frame made, two corners). Refused as the command
is for a window or frame of no size.
