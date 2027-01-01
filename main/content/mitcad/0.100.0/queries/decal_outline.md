{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "decal_outline",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/decal_outline.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/decal_outline.json)

Decals

## Upstream example (not replay-verified)

```json
{
  "at": [
    20,
    20,
    20
  ],
  "face": {
    "body": "F1.b0",
    "face": "F1:top"
  },
  "pixels": [
    400,
    200
  ],
  "query": "decal_outline",
  "width": 30
}
```

## Native reference text

Decals

| Query | Fields | Result |
|---|---|---|
| `decal_outline` | `face`, `occurrence`, `pixels`, and `at` or `center`, `angle`, `flip`, `width`, `height`, `lock_aspect` (true when left out), `default_width` (the width without `width` or `height`, mm; 20 when left out); `opacity` is taken and not used | where a decal of an image that many pixels large would lie (a panel's live result): `surface`, `center` (`at` taken onto the face: a panel's X and Y), `size` (`[width, height]`, mm), `corners`, `mesh` |
