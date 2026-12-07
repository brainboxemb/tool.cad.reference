{
  "referenceBackend": "mitcad",
  "referenceCategory": "features",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "table_pattern",
  "type": "reference",
  "url": "/mitcad/0.83.0/features/table_pattern.html"
}

Features · headless MCP

[Native JSON](../../../../mitcad/0.83.0/features/table_pattern.json)

Table Pattern: table\_pattern

## Native reference text

## Table Pattern: table_pattern

```json
{"type": "table_pattern", "objects": {"type": "features", "features": ["F4"]}, "table": "Pockets", "placement": {"x": "X", "y": "Y"}, "variables": {"W": "Pocket_W"}}
```

A copy per row of a design table (`objects`, `table`, `placement`, `variables`:
columns to parameters; row k is `inst<k>`, mount frame `row<k>`),
at the row's place and built with the row's parameter values. Fields, rows
that fail and limits: [docs/table-patterns.md](../../../docs/table-patterns.md).
