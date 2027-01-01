{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "build_mount_shaft_preview",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/build_mount_shaft_preview.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/build_mount_shaft_preview.json)

Mount Component: a shaft into a hole

## Upstream example (not replay-verified)

```json
{
  "component": "Rod",
  "point": [
    20,
    203,
    1
  ],
  "query": "build_mount_shaft_preview",
  "shaft": {
    "body": "F4.b0",
    "face": "F4:side0"
  }
}
```

## Native reference text

Mount Component: a shaft into a hole

| Query | Fields | Result |
|---|---|---|
| `build_mount_shaft_preview` | `build_mount_shaft`'s fields, and `point` (top level: the pointer, in the Build host) | the shaft mount previewed without changing the design: `component`, `name`, `kind` `shaft`, `placed` (whether a hole places it), `placement` (`origin`, `x`, `y`, `z` in the design), `shaft_diameter`, `hole_diameter`, `hole_length`, `blind`, `depth`, `mouth` and `inward` (in the design), `joint`, `warnings`; `moved` (the move from where the component is drawn now, as rows) and `occurrence` (its path from the root) when it has an occurrence in the Build host. With no `hole` and a `point`, the shaft's ghost with its tip at the point, turned as it is now |
