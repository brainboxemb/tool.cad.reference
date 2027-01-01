{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "symbol_origin",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/symbol_origin.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/symbol_origin.json)

The Symbol Library \> \`symbol\_origin\` query

## Native reference text

### `symbol_origin` query

Where placed blocks come from.

```json
{"query": "symbol_origin", "drawing": "D1", "handles": ["2C"]}
```

- `sketch` and `instances`, or `drawing`, `sheet` and `handles`.
- Answer: `placed`, one for each that was placed from a library: `handle` or
  `instance`, `library`, `id`, `version` (as placed), `name` and `latest`
  (its library's version now; null when the library has it no more).
