{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "unused_resources",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/unused_resources.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/unused_resources.json)

Optimize Design: unused resources

## Native reference text

Optimize Design: unused resources

| Query | Fields | Result |
|---|---|---|
| `unused_resources` | | `{"kinds": [{"kind", "items": [{"id", "name", "bytes", "freed_by"}], "bytes"}], "bytes"}`, the kinds in the order below, a kind without unused items left out |

## Optimize Design: unused resources

```json
{"query": "unused_resources"}
```
