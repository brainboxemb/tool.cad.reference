{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "image_reference_image",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/image_reference_image.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/image_reference_image.json)

Image references

## Upstream example (not replay-verified)

```json
{
  "name": "Image1",
  "query": "image_reference_image"
}
```

## Native reference text

Image references

| Query | Fields | Result |
|---|---|---|
| `image_reference_image` | `name` | `name`, `format`, `pixels`, `sha256`, `data` (the file's bytes, base64) |
