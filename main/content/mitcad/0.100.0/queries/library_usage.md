{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "library_usage",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/library_usage.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/library_usage.json)

Component libraries \> The library parts a design uses

## Upstream example (not replay-verified)

```json
{
  "query": "library_usage"
}
```

## Native reference text

Component libraries > The library parts a design uses

| Query | Fields | Result |
|---|---|---|
| `library_usage` | none | `parts`: one per library component, `{"library", "url", "component", "count", "rows"}` |
