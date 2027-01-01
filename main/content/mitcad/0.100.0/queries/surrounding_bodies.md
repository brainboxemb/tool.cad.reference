{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "surrounding_bodies",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/surrounding_bodies.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/surrounding_bodies.json)

Surrounding bodies

## Upstream example (not replay-verified)

```json
{
  "body": "F2.b0",
  "occurrence": "O1",
  "query": "surrounding_bodies",
  "within": 2
}
```

## Native reference text

Surrounding bodies

| Query | Fields | Result |
|---|---|---|
| `surrounding_bodies` | `body` (uid), `occurrence` (the path from the root by ids, `"O1/O4"`, that places it; none or `""` for a body of the root, and none for a component placed once), `within` (mm, default 1, 0 or more) | `within`; `anchor` {`body`, `occurrence`, `name`}; `bodies`: every other placed body whose shortest distance to it is at most `within`, the nearest first (then by body and occurrence), each `body`, `occurrence` (ids, `""` in the root), `name`, `visible` (as the `instances` query says: its own light bulb, its component's Bodies folder and every occurrence on its path), `distance` (mm, 0 for touching or overlapping bodies); `measured` (the pairs the kernel measured) |

## Surrounding bodies

The 3D view's Show Surrounding Bodies
([app/COMMANDS.md](../../../../app/COMMANDS.md), "Show Surrounding
Bodies") shows for a while the hidden bodies around a right-clicked body.
The `surrounding_bodies` query says which bodies those are.
