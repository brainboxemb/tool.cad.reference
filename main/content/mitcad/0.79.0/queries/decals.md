{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "decals",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/decals.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/decals.json)

Decals

## Native reference text

Decals

| Query | Fields | Result |
|---|---|---|
| `decals` | | per decal, in the order they were inserted: `name`, `visible`, `face`, `occurrence` (when it has one), `center`, `angle`, `width`, `height`, `lock_aspect`, `flip`, `opacity`, `file_name`, `format`, `pixels` (`[width, height]`), `sha256` (of the file's bytes), and at the marker `surface` (`plane`, `cylinder` or `cone`), `corners` (top left, top right, bottom right, bottom left, design coordinates) and `mesh`, or `error` |
