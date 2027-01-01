{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "appearance_image",
  "type": "reference",
  "url": "/mitcad/0.100.0/queries/appearance_image.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.100.0/queries/appearance_image.json)

Queries

## Upstream example (not replay-verified)

```json
{
  "id": "my_red",
  "map": "base_color",
  "query": "appearance_image"
}
```

## Native reference text

Queries

| Query | Fields | Result |
|---|---|---|
| `appearance_image` | `id`, `map` (`base_color` default, `normal`, `roughness`, `metalness`, `occlusion`) | an embedded image of an appearance's texture set: `data` (base64), `format`, `sha256` ([Textures](app-and-agents.md#textures), [Texture map sets](app-and-agents.md#texture-map-sets)) |

## Library textures

- An embedded set is the look's texture in this design: the `appearances`
  query lists the look (still `library`) with that texture, its images as
  `"embedded": true` with their digests, `appearance_image` gives them,
  and the views, the renderer and the exports use them. The look keeps the
  library's colour and other parameters: its colour stays the colour of
  drawings, exports and wherever textures are not drawn. A copy of the
  look (`create_appearance` with `based_on`) takes the set. A look with a
  built-in texture (the woods and panels) shows the fetched set instead.

### Placing on a hole frame > What a placed part shows

`mount_preview` with `"looks": true` also answers `looks`: what each body of
the part shows once it is inserted, for a picture of the part before it is in
the design (Place Component draws it so). One entry per body, in the order of
the bodies in the shape that `analysis_shape` `mount_preview` gives (the only
body itself, else a compound of them):

- An appearance of the part's own design keeps the id it has there: another
  library's may have the same id for another look, and the insert then gives
  it a free one (`finish_brass_2`). Its embedded images are in `images`, by
  the map (`base_color`, `normal`, ...) as base64, as `appearance_image`
  cannot give them yet. A library appearance is listed as this design shows
  it, without `images`.

### Appearances > Textures

- The `appearance_image` query (`id`, `map`) gives an embedded image:
  `data` (base64), `format` (`png`, `jpeg`) and `sha256`
  ([Queries](core.md#queries)).

### Appearances > Texture map sets

- **`appearance_image`** takes `map` (`base_color`, the default, or a map
  above, `displacement` included) and gives that image; another name is
  refused with the maps it knows (`“height” is no map: base_color,
  normal, roughness, metalness, occlusion or displacement`).

Code: `core/model-base/src/appearance.rs` (`Texture::displacement`,
`TextureMap::amount`, `displacement_amount`, `has_base_image`, `MAPS`,
`check`), `core/model/src/document/appearances.rs`,
`core/model/src/exchange/usdz.rs`, `core/model-api/src/classes.rs`
(`texture_path`), `core/mcp/src/schemas/appearance.rs`. Tests:
`core.model-tests.appearance`'s `texture_map_tests` and
`texture_maps_4093_tests` (the displacement map's round trip through the
listing, `appearance_image`, the file and undo, its default amount;
amounts refused; the base colour image removed keeps the occlusion, the
size and the projection, saved and opened; the last image refused; the
keys an older version refuses), `tools/cli/tests/texture_maps.json`.

### Appearances > Built-in wood and panel textures

- **Listed as embedded images:** the `appearances` query lists each image
  as `"embedded": true` with its `image_sha256`, as a design's embedded
  ones, `path` `<id>-color.jpg`, `<id>-normal.jpg`, `<id>-roughness.jpg`,
  and `source` `{"id": "mitcad", "asset": "<id>", "resolution": "1k",
  "license": "MIT"}`; `appearance_image` gives the bytes.
