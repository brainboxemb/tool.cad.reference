{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "export_materials",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/export_materials.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/export_materials.json)

Material properties

## Upstream example (not replay-verified)

```json
{
  "format": "csv",
  "query": "export_materials"
}
```

## Native reference text

Material properties

| Query | Fields | Result |
|---|---|---|
| `export_materials` | `format` (`json` or `csv`), `ids` (the design's and built-in materials; the design's own when left out and no `materials` are given), `materials` (materials given whole, as `materials` or `library_items` list them: a library's items), `units` (the design's when left out), `temperature` (the preferred unit when left out) | `text` (the file), `count`, `format`, `units`, `temperature` |
