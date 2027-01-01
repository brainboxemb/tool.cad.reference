{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "decal_image",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/decal_image.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/decal_image.json)

Decals

## Upstream example (not replay-verified)

```json
{
  "name": "Decal1",
  "query": "decal_image"
}
```

## Native reference text

Decals

| Query | Fields | Result |
|---|---|---|
| `decal_image` | `name` | `name`, `format`, `pixels`, `sha256`, `data` (the file's bytes, base64) |
