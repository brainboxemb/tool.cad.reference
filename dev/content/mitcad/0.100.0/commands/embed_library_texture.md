{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "embed_library_texture",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/embed_library_texture.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/embed_library_texture.json)

Library textures

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/embed_library_texture.json)

## Native command JSON Schema

Embeds a texture set in the design for a library appearance: the look then shows that texture in this design, which keeps it. Every image is embedded (data, or embedded with image\_sha256 of an image the design has). No undo step: undo keeps it; the design is modified until saved. null takes it away. Result: changed. Its reference: model\_reference \{"command": "embed\_library\_texture"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` appearance ` | ` string ` | Yes | The library appearance (the appearances query lists its online\_texture) |  |
| ` cmd ` | ` "embed_library_texture" ` | Yes |  |  |
| ` texture ` | ` object \| null ` | No | The texture, or null for none: an image repeated over the body (path, or data: the image's bytes as base64 with path the file's name), size \[width, height\] in mm (default \[100, 100\]), rotation (radians), projection, and the set's other maps (normal, roughness, metalness, occlusion, displacement: each \{path or data, channel, factor\}; the displacement map's amount in mm, default 0.5), source, and tint (a color multiplying the image's); path may be left out when another map has an image |  |


### Structure: ` texture `

- ` data ` — ` string `: The image's bytes as base64 (embedded: no file is read)
- ` displacement ` — ` object `: A gray height map rendered as surface relief: \{path or data, amount (mm, white above black, default 0.5)\}
- ` metalness ` — ` object `: The metalness map
- ` normal ` — ` object `: The normal map
- ` occlusion ` — ` object `: The occlusion map
- ` path ` — ` string `: The base color image file, relative to the design file's folder or absolute; with data, the name of the file the image came from; left out: no base color image
- ` projection ` — ` string `: How it is put onto a body: box (from the three axes, the default), planar (along Z), uv (the body's own texture coordinates), grain (along each face's grain: each face from a plane of its own, the image's width along the face's longest side, as the built-in woods and panels lay it), rings (around the body's grain direction, set\_body\_grain, else its Z axis: the image's width round the axis, its height along a cylinder's side and outward on its ends, as the built-in turned metals lay it); enum: ` ["box", "planar", "uv", "grain", "rings"] `
- ` rotation ` — ` number `: The image's rotation, radians
- ` roughness ` — ` object `: The roughness map
- ` size ` — ` array ` of (` number `): One repeat of the image on the body, \[width, height\] in mm; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` source ` — ` object `: Where the set came from: \{id, asset, resolution, license, url\}
- ` tint ` — ` array ` of (` number `): A color that multiplies the base color image's (default white: the image as it is), so one image gives several colors, for example a darker wood: sRGB \[r, g, b\], each in \[0, 1\]; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: minimum: ` 0 `; maximum: ` 1 `

### Upstream examples (not replay-verified)

```json
[
  {
    "appearance": "wood_walnut",
    "cmd": "embed_library_texture",
    "texture": null
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Embeds a texture set in the design for a library appearance: the look then shows that texture in this design, which keeps it. Every image is embedded (data, or embedded with image_sha256 of an image the design has). No undo step: undo keeps it; the design is modified until saved. null takes it away. Result: changed. Its reference: model_reference {\"command\": \"embed_library_texture\"}.",
  "examples": [
    {
      "appearance": "wood_walnut",
      "cmd": "embed_library_texture",
      "texture": null
    }
  ],
  "properties": {
    "appearance": {
      "description": "The library appearance (the appearances query lists its online_texture)",
      "type": "string"
    },
    "cmd": {
      "const": "embed_library_texture"
    },
    "texture": {
      "description": "The texture, or null for none: an image repeated over the body (path, or data: the image's bytes as base64 with path the file's name), size [width, height] in mm (default [100, 100]), rotation (radians), projection, and the set's other maps (normal, roughness, metalness, occlusion, displacement: each {path or data, channel, factor}; the displacement map's amount in mm, default 0.5), source, and tint (a color multiplying the image's); path may be left out when another map has an image",
      "properties": {
        "data": {
          "description": "The image's bytes as base64 (embedded: no file is read)",
          "type": "string"
        },
        "displacement": {
          "description": "A gray height map rendered as surface relief: {path or data, amount (mm, white above black, default 0.5)}",
          "type": "object"
        },
        "metalness": {
          "description": "The metalness map",
          "type": "object"
        },
        "normal": {
          "description": "The normal map",
          "type": "object"
        },
        "occlusion": {
          "description": "The occlusion map",
          "type": "object"
        },
        "path": {
          "description": "The base color image file, relative to the design file's folder or absolute; with data, the name of the file the image came from; left out: no base color image",
          "type": "string"
        },
        "projection": {
          "description": "How it is put onto a body: box (from the three axes, the default), planar (along Z), uv (the body's own texture coordinates), grain (along each face's grain: each face from a plane of its own, the image's width along the face's longest side, as the built-in woods and panels lay it), rings (around the body's grain direction, set_body_grain, else its Z axis: the image's width round the axis, its height along a cylinder's side and outward on its ends, as the built-in turned metals lay it)",
          "enum": [
            "box",
            "planar",
            "uv",
            "grain",
            "rings"
          ],
          "type": "string"
        },
        "rotation": {
          "description": "The image's rotation, radians",
          "type": "number"
        },
        "roughness": {
          "description": "The roughness map",
          "type": "object"
        },
        "size": {
          "description": "One repeat of the image on the body, [width, height] in mm",
          "items": {
            "type": "number"
          },
          "maxItems": 2,
          "minItems": 2,
          "type": "array"
        },
        "source": {
          "description": "Where the set came from: {id, asset, resolution, license, url}",
          "type": "object"
        },
        "tint": {
          "description": "A color that multiplies the base color image's (default white: the image as it is), so one image gives several colors, for example a darker wood: sRGB [r, g, b], each in [0, 1]",
          "items": {
            "maximum": 1,
            "minimum": 0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        }
      },
      "type": [
        "object",
        "null"
      ]
    }
  },
  "required": [
    "cmd",
    "appearance"
  ],
  "title": "embed_library_texture",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Library textures

| Command | Fields | Result |
|---|---|---|
| `embed_library_texture` | `appearance` (a library appearance's id), `texture` (an appearance's texture, every image embedded: its `data`, or `"embedded": true` with the `image_sha256` of an image the design has; null or left out: the embedded set taken away) | `changed` (false when the design had that very set, or none to take away); no undo step |

## Library textures

Each library appearance whose surface shows names a CC0 texture set on
the internet: every wood, plywood and panel, every metal, the black
plastic and the rubber. The sets are photographed or scanned ones of Poly
Haven and, where Poly Haven has none, ambientCG; the one list of them,
with each set's page, size and licence, is
`core/model-base/src/appearance/online_textures.rs`, shown in the user
guide's table "The library's textures" (a test keeps both alike). The
model never uses the network: the application fetches a set when its look
becomes used in the design and embeds it with `embed_library_texture`.

```json
{"query": "appearances"}
{"cmd": "embed_library_texture", "appearance": "wood_walnut", "texture": {"path": "walnut_veneer_diff_2k.jpg", "data": "<base64>", "size": [1800, 1800], "rotation": 1.5708, "projection": "grain", "normal": {"path": "walnut_veneer_nor_gl_2k.jpg", "data": "<base64>"}, "source": {"id": "polyhaven", "asset": "walnut_veneer", "resolution": "2k", "license": "CC0-1.0", "url": "https://polyhaven.com/a/walnut_veneer"}}}
{"cmd": "embed_library_texture", "appearance": "wood_walnut", "texture": null}
```

## Appearances

- **The listing:** `display_color` is sRGB, the colour of the shaded view
  without textures, exports and drawings: the base colour, times the
  texture's `tint` in linear light where it has one. `class` is its own,
  a library appearance's by its id, else `other`. `bodies` holds the uids
  of bodies that use it, also those not at the marker, `faces` the
  `{"body", "face"}` of faces that use it. The texture is listed with its
  embedded images as digests, no image data for any appearance
  ([Texture map sets](#texture-map-sets)). A library look whose texture
  set can be fetched has `online_texture`
  ([Library textures: CC0 texture sets fetched for library looks](linked-designs.md#library-textures),
  `embed_library_texture`).

## Optimize Design: unused resources

| `kind` | Item | `id` |
|---|---|---|
| `library_texture` | a texture set fetched for a library appearance (`embed_library_texture`) | the library appearance's id |
| `appearance` | a design's own appearance | its id |
| `material` | a design's own material | its id |
| `print_profile` | a printer or process profile | its id |
| `sketch_block` | a sketch block | its number |
| `property_type` | an own property type (not those the print settings keep for their profiles and keys) | its name |
| `cam_machine` | a CAM machine | its id |
| `cam_post` | a CAM post of the user's own the design keeps | its id |
| `cam_holder` | a tool holder of the user's own the design keeps | its id |
| `table` | a table | its name |
| `parameter` | a user parameter | its name |

- A material takes its hand-set purge volumes with it, as
  `delete_material` does (a copy of a built-in material leaves the
  built-in one in its place). A library look's set goes as
  `embed_library_texture` with null takes it away, but as this undo step.
  Parameters go after those that refer to them, tables after the
  parameters that read them.
