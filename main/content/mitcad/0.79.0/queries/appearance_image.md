{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "appearance_image",
  "type": "reference",
  "url": "/mitcad/0.79.0/queries/appearance_image.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.79.0/queries/appearance_image.json)

Queries

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `appearance_image` | `id`, `map` (`base_color` default, `normal`, `roughness`, `metalness`, `occlusion`) | an embedded image of an appearance's texture set: `data` (base64), `format`, `sha256` ([Textures](#textures), [Texture map sets](#texture-map-sets)) |

### Commands > Textures

- The `appearance_image` query (`id`) gives an embedded image: `data`
  (base64), `format` (`png`, `jpeg`) and `sha256`.

### Commands > Texture map sets

- **`appearance_image`** takes `map` (`base_color`, the default, or a map
  above) and gives that image.

### Commands > Built-in wood and panel textures

- **Listed as embedded images:** the `appearances` query lists each image
  as `"embedded": true` with its `image_sha256`, as a design's embedded
  ones, `path` `<id>-color.jpg`, `<id>-normal.jpg`, `<id>-roughness.jpg`,
  and `source` `{"id": "mitcad", "asset": "<id>", "resolution": "1k",
  "license": "MIT"}`; `appearance_image` gives the bytes. The query lists
  no image data for any appearance (the images are megabytes, and the
  application asks often).
