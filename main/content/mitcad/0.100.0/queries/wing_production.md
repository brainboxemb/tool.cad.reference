{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "wing_production",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/wing_production.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/wing_production.json)

Wing parts

## Native reference text

Wing parts

| Query | Fields | Answer |
|---|---|---|
| `wing_production` | `uid`, a computed Wing Structure | `structure` (its name), `parts`, `groups`, `stock`, `totals` and `left_out`, below. Nothing changes in the design |

## Wing parts

```json
{"query": "wing_production", "uid": "F2"}
```

It lists the bodies the structure has now, so an edit leaves no part of before:
