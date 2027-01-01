{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "link_items",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/link_items.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/link_items.json)

Notebook

## Upstream example (not replay-verified)

```json
{
  "query": "link_items",
  "text": "rib"
}
```

## Native reference text

Notebook

| Query | Fields | Result |
|---|---|---|
| `link_items` | `text`, `component`, `at` (what is at that spot), `limit` | `items`, each with its `target` and the `link` to write; `total` |

## Notebook

A target is `{"item": …}` with a [comment's target](#comments),
`{"component": "C2"}`, `{"annotation": 3}`, `{"place": 2}`, `{"todo": 12}`,
`{"page": 1}`, `{"file": 1}` or `{"drawing": …}`, as `link_items` gives it.
