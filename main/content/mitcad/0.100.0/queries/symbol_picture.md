{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "symbol_picture",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/symbol_picture.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/symbol_picture.json)

The Symbol Library \> \`symbol\_picture\` query

## Native reference text

### `symbol_picture` query

A symbol drawn about its base point.

```json
{"query": "symbol_picture", "symbol": "mitcad:Lamp", "pixels": 64,
 "sketch": true}
```

- `pixels`: how large it is painted (the fineness of its curves; 200 when
  left out). `sketch`: also `outline`, the lines a sketch takes of it in
  millimeters, and `left_out`.
- Answer: `rect` (its extents), `draw` (`lines`, `fills`, `dots`, `texts`,
  as the drafting view's groups) and `mm_per_unit`.
