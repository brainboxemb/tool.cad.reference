{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "create_appearance",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/create_appearance.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/create_appearance.json)

Commands \> Appearances

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/create_appearance.json)

## Native command JSON Schema

Adds an appearance to the document; the fields given set its parameters, the others are those of based\_on or the defaults. Result: id. Its reference: model\_reference \{"command": "create\_appearance"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "create_appearance" ` | Yes |  |  |
| ` base_color ` | ` array ` of (` number `) | No | The base colour: sRGB \[r, g, b\], each in \[0, 1\] | minItems: ` 3 `; maxItems: ` 3 ` |
| ` based_on ` | ` string ` | No | create\_appearance only: the library or document appearance whose parameters it starts from (the defaults without it) |  |
| ` class ` | ` string \| null ` | No | Its class; null or other: none | enum: ` ["metal", "plastic", "fdm_plastic", "resin", "wood", "other", null] ` |
| ` coat ` | ` number ` | No | Clear coat, 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |
| ` coat_roughness ` | ` number ` | No | The clear coat's roughness, 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |
| ` emission ` | ` number ` | No | Emitted light, 0 to 1000 | minimum: ` 0 `; maximum: ` 1000 ` |
| ` emission_color ` | ` array ` of (` number `) | No | The emitted light's colour: sRGB \[r, g, b\], each in \[0, 1\] | minItems: ` 3 `; maxItems: ` 3 ` |
| ` id ` | ` string ` | No | create: its id (letters, digits, \_ and -; the next free custom\<n\> when left out); edit: the appearance changed (needed: the API refuses an edit without it) | pattern: ` "^[A-Za-z0-9_-]+$" ` |
| ` ior ` | ` number ` | No | The index of refraction, 1 to 5 | minimum: ` 1 `; maximum: ` 5 ` |
| ` metalness ` | ` number ` | No | Metalness, 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |
| ` name ` | ` string ` | No | Its name (Appearance\<n\> when left out) |  |
| ` opacity ` | ` number ` | No | Opacity, 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |
| ` roughness ` | ` number ` | No | Roughness, 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |
| ` specular ` | ` number ` | No | Specular, 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |
| ` texture ` | ` object \| null ` | No | The texture, or null for none: an image repeated over the body (path, or data: the image's bytes as base64 with path the file's name), size \[width, height\] in mm (default \[100, 100\]), rotation (radians), projection, and the set's other maps (normal, roughness, metalness, occlusion: each \{path or data, channel, factor\}) and source |  |
| ` transmission ` | ` number ` | No | Transmission (see-through like glass), 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |


### Structure: ` base_color `

- ` Array item ` — ` number `: minimum: ` 0 `; maximum: ` 1 `

### Structure: ` emission_color `

- ` Array item ` — ` number `: minimum: ` 0 `; maximum: ` 1 `

### Structure: ` texture `

- ` data ` — ` string `: The image's bytes as base64 (embedded: no file is read)
- ` metalness ` — ` object `: The metalness map
- ` normal ` — ` object `: The normal map
- ` occlusion ` — ` object `: The occlusion map
- ` path ` — ` string ` (required in this object): The image file, relative to the design file's folder or absolute; with data, the name of the file the image came from
- ` projection ` — ` string `: How it is put onto a body: box (from the three axes, the default), planar (along Z), uv (the body's own texture coordinates); enum: ` ["box", "planar", "uv"] `
- ` rotation ` — ` number `: The image's rotation, radians
- ` roughness ` — ` object `: The roughness map
- ` size ` — ` array ` of (` number `): One repeat of the image on the body, \[width, height\] in mm; minItems: ` 2 `; maxItems: ` 2 `
    - ` Array item ` — ` number `
- ` source ` — ` object `: Where the set came from: \{id, asset, resolution, license, url\}

### Upstream examples (not replay-verified)

```json
[
  {
    "base_color": [
      0.8,
      0.05,
      0.05
    ],
    "cmd": "create_appearance",
    "id": "red_gloss",
    "name": "Red gloss",
    "roughness": 0.2
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds an appearance to the document; the fields given set its parameters, the others are those of based_on or the defaults. Result: id. Its reference: model_reference {\"command\": \"create_appearance\"}.",
  "examples": [
    {
      "base_color": [
        0.8,
        0.05,
        0.05
      ],
      "cmd": "create_appearance",
      "id": "red_gloss",
      "name": "Red gloss",
      "roughness": 0.2
    }
  ],
  "properties": {
    "base_color": {
      "description": "The base colour: sRGB [r, g, b], each in [0, 1]",
      "items": {
        "maximum": 1,
        "minimum": 0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "based_on": {
      "description": "create_appearance only: the library or document appearance whose parameters it starts from (the defaults without it)",
      "type": "string"
    },
    "class": {
      "description": "Its class; null or other: none",
      "enum": [
        "metal",
        "plastic",
        "fdm_plastic",
        "resin",
        "wood",
        "other",
        null
      ],
      "type": [
        "string",
        "null"
      ]
    },
    "cmd": {
      "const": "create_appearance"
    },
    "coat": {
      "description": "Clear coat, 0 to 1",
      "maximum": 1,
      "minimum": 0,
      "type": "number"
    },
    "coat_roughness": {
      "description": "The clear coat's roughness, 0 to 1",
      "maximum": 1,
      "minimum": 0,
      "type": "number"
    },
    "emission": {
      "description": "Emitted light, 0 to 1000",
      "maximum": 1000,
      "minimum": 0,
      "type": "number"
    },
    "emission_color": {
      "description": "The emitted light's colour: sRGB [r, g, b], each in [0, 1]",
      "items": {
        "maximum": 1,
        "minimum": 0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "id": {
      "description": "create: its id (letters, digits, _ and -; the next free custom<n> when left out); edit: the appearance changed (needed: the API refuses an edit without it)",
      "pattern": "^[A-Za-z0-9_-]+$",
      "type": "string"
    },
    "ior": {
      "description": "The index of refraction, 1 to 5",
      "maximum": 5,
      "minimum": 1,
      "type": "number"
    },
    "metalness": {
      "description": "Metalness, 0 to 1",
      "maximum": 1,
      "minimum": 0,
      "type": "number"
    },
    "name": {
      "description": "Its name (Appearance<n> when left out)",
      "type": "string"
    },
    "opacity": {
      "description": "Opacity, 0 to 1",
      "maximum": 1,
      "minimum": 0,
      "type": "number"
    },
    "roughness": {
      "description": "Roughness, 0 to 1",
      "maximum": 1,
      "minimum": 0,
      "type": "number"
    },
    "specular": {
      "description": "Specular, 0 to 1",
      "maximum": 1,
      "minimum": 0,
      "type": "number"
    },
    "texture": {
      "description": "The texture, or null for none: an image repeated over the body (path, or data: the image's bytes as base64 with path the file's name), size [width, height] in mm (default [100, 100]), rotation (radians), projection, and the set's other maps (normal, roughness, metalness, occlusion: each {path or data, channel, factor}) and source",
      "properties": {
        "data": {
          "description": "The image's bytes as base64 (embedded: no file is read)",
          "type": "string"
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
          "description": "The image file, relative to the design file's folder or absolute; with data, the name of the file the image came from",
          "type": "string"
        },
        "projection": {
          "description": "How it is put onto a body: box (from the three axes, the default), planar (along Z), uv (the body's own texture coordinates)",
          "enum": [
            "box",
            "planar",
            "uv"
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
        }
      },
      "required": [
        "path"
      ],
      "type": [
        "object",
        "null"
      ]
    },
    "transmission": {
      "description": "Transmission (see-through like glass), 0 to 1",
      "maximum": 1,
      "minimum": 0,
      "type": "number"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "create_appearance",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP refuses a texture (or texture map) read from a file (path without data): give the image as data (base64).",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Commands > Appearances

| Command | Fields | Result |
|---|---|---|
| `create_appearance` | `id` (letters, digits, `_`, `-`; the next free `custom<n>` when left out), `name` (`Appearance<n>` when left out), `based_on` (a library or document appearance whose parameters it starts from; the defaults above without it), any parameters | `id`; undo step `Create Appearance Red` |

### Commands > Textures

- `"data"` in a `create_appearance` or `edit_appearance` texture embeds the
  image: base64 of a PNG or JPEG file (checked by its first bytes; at most
  32 MB). `path` then names the file it came from. The `appearances` query
  lists an embedded texture with `"embedded": true` and `"image_sha256"`
  (the digest of the image file) instead of its data; that form sent back
  keeps the embedded image (`"embedded": true` without `data` keeps the
  image the appearance has, or that of `based_on` for a new one; refused
  when there is none), so the application changes a texture's size or
  rotation without sending the image again. A texture without `data` and
  `embedded` reads its file again.

### Commands > Texture map sets

```json
{"cmd": "create_appearance", "name": "Oak veneer", "texture": {
  "path": "oak_diff_2k.jpg", "data": "/9j/4AAQ…", "size": [300, 300],
  "normal": {"path": "oak_nor_gl_2k.png", "data": "iVBORw0K…"},
  "roughness": {"path": "oak_rough_2k.png", "data": "iVBORw0K…"},
  "source": {"id": "polyhaven", "asset": "oak_veneer_01", "resolution": "2k",
             "license": "CC0-1.0", "url": "https://polyhaven.com/a/oak_veneer_01"}}}
```

### Commands > Built-in wood and panel textures

- **Designs do not change:** a library appearance is never saved, so a
  design that uses one of these ids shows the textures when it opens,
  its file unchanged; a design's own appearance (a copy made before)
  keeps what it has. A copy made now (`create_appearance` with
  `based_on`) takes the set and embeds its three images in the design
  file, once each.
