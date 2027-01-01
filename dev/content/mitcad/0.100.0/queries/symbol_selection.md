{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "symbol_selection",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/symbol_selection.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/symbol_selection.json)

The Symbol Library \> \`symbol\_selection\` query

## Native reference text

### `symbol_selection` query

What a selection would be as a symbol, as Export as Symbol starts with.

```json
{"query": "symbol_selection", "drawing": "D1", "handles": ["2A", "2B"]}
```

- `sketch` and `items`, or `drawing`, `sheet` and `handles`; `base`: the
  base point (when left out the selection's middle, or its block's own);
  `pixels` as above.
- Answer: `base`, `rect` and `draw` about it, `left_out` (what cannot be in
  a symbol) and `name` (its block's when the selection is one block, else
  null).
