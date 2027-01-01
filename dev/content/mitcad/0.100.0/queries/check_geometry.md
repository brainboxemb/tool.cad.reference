{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "check_geometry",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/check_geometry.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/check_geometry.json)

Check geometry

## Native reference text

Check geometry

| Query | Fields | Result |
|---|---|---|
| `check_geometry` | `bodies`, `gap`, `small`, `intersections` (below) | the limits, `bodies`, `findings`, `counts`, `unlisted` and `gaps_between` (below) |

## Check geometry

```json
{"query": "check_geometry",
 "bodies": ["F2.b0", {"body": "F3.b0", "occurrence": "O1"}],
 "gap": 1, "small": 0.01, "intersections": true}
```
