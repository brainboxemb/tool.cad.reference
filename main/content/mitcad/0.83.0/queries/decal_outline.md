{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.83.0",
  "title": "decal_outline",
  "type": "reference",
  "url": "/mitcad/0.83.0/queries/decal_outline.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.83.0/queries/decal_outline.json)

Decals

## Native reference text

Decals

| Query | Fields | Result |
|---|---|---|
| `decal_outline` | `face`, `occurrence`, `pixels`, and `at` or `center`, `angle`, `flip`, `width`, `height`, `lock_aspect` (true when left out), `default_width` (the width without `width` or `height`, mm; 20 when left out); `opacity` is taken and not used | where a decal of an image that many pixels large would lie (a panel's live result): `surface`, `center` (`at` taken onto the face: a panel's X and Y), `size` (`[width, height]`, mm), `corners`, `mesh` |
