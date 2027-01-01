{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "image_reference_outline",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/image_reference_outline.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/image_reference_outline.json)

Image references

## Upstream example (not replay-verified)

```json
{
  "at": [
    0,
    0,
    0
  ],
  "pixels": [
    1600,
    1200
  ],
  "plane": "xy",
  "query": "image_reference_outline",
  "width": 400
}
```

## Native reference text

Image references

| Query | Fields | Result |
|---|---|---|
| `image_reference_outline` | `plane`, `occurrence`, `pixels`, and `at` or `center`, `angle`, `flip`, `scale` or `width` (96 to the inch when neither) | `corners`: where an image of that many pixels would lie (a panel's preview); `center`: its centre in the plane's frame (`at` projected onto the plane: a panel's X and Y) |
