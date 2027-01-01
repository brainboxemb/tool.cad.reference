{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "purge_defaults",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/purge_defaults.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/purge_defaults.json)

Purge volumes

## Upstream example (not replay-verified)

```json
{
  "color": "#FF0000",
  "query": "purge_defaults"
}
```

## Native reference text

Purge volumes

| Query | Fields | Result |
|---|---|---|
| `purge_defaults` | `color` (`#RRGGBB`; mid grey when left out) | `{purge_into, purge_out}`: what a material of that colour without its own values takes (the material editor's empty fields) |
