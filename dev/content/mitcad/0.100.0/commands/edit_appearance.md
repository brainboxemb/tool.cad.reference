{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "edit_appearance",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/edit_appearance.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/edit_appearance.json)

Appearances

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/edit_appearance.json)

## Native command JSON Schema

Changes the given parameters of a document appearance (id). Its reference: model\_reference \{"command": "edit\_appearance"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "edit_appearance" ` | Yes |  |  |
| ` base_color ` | ` array ` of (` number `) | No | The base color: sRGB \[r, g, b\], each in \[0, 1\] | minItems: ` 3 `; maxItems: ` 3 ` |
| ` based_on ` | ` string ` | No | create\_appearance only: the library or document appearance whose parameters it starts from (the defaults without it) |  |
| ` class ` | ` string \| null ` | No | Its class; null or other: none | enum: ` ["metal", "plastic", "fdm_plastic", "resin", "wood", "other", null] ` |
| ` coat ` | ` number ` | No | Clear coat, 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |
| ` coat_roughness ` | ` number ` | No | The clear coat's roughness, 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |
| ` emission ` | ` number ` | No | Emitted light, 0 to 1000 | minimum: ` 0 `; maximum: ` 1000 ` |
| ` emission_color ` | ` array ` of (` number `) | No | The emitted light's color: sRGB \[r, g, b\], each in \[0, 1\] | minItems: ` 3 `; maxItems: ` 3 ` |
| ` filament_rgba ` | ` boolean ` | No | Whether a Bambu-family slicer gets the filament's color with the opacity as its alpha (#RRGGBBAA); an imported #RRGGBBAA filament color sets it. Left out: as it is (false for a new one: #RRGGBB) |  |
| ` id ` | ` string ` | No | create: its id (letters, digits, \_ and -; the next free custom\<n\> when left out); edit: the appearance changed (needed: the API refuses an edit without it) | pattern: ` "^[A-Za-z0-9_-]+$" ` |
| ` ior ` | ` number ` | No | The index of refraction, 1 to 5 | minimum: ` 1 `; maximum: ` 5 ` |
| ` metalness ` | ` number ` | No | Metalness, 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |
| ` name ` | ` string ` | No | Its name (Appearance\<n\> when left out) |  |
| ` opacity ` | ` number ` | No | Opacity, 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |
| ` roughness ` | ` number ` | No | Roughness, 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |
| ` specular ` | ` number ` | No | Specular, 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |
| ` texture ` | ` object \| null ` | No | The texture, or null for none: an image repeated over the body (path, or data: the image's bytes as base64 with path the file's name), size \[width, height\] in mm (default \[100, 100\]), rotation (radians), projection, and the set's other maps (normal, roughness, metalness, occlusion, displacement: each \{path or data, channel, factor\}; the displacement map's amount in mm, default 0.5), source, and tint (a color multiplying the image's); path may be left out when another map has an image |  |
| ` transmission ` | ` number ` | No | Transmission (see-through like glass), 0 to 1 | minimum: ` 0 `; maximum: ` 1 ` |


### Structure: ` base_color `

- ` Array item ` — ` number `: minimum: ` 0 `; maximum: ` 1 `

### Structure: ` emission_color `

- ` Array item ` — ` number `: minimum: ` 0 `; maximum: ` 1 `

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
    "cmd": "edit_appearance",
    "id": "red_gloss",
    "roughness": 0.4,
    "texture": null
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes the given parameters of a document appearance (id). Its reference: model_reference {\"command\": \"edit_appearance\"}.",
  "examples": [
    {
      "cmd": "edit_appearance",
      "id": "red_gloss",
      "roughness": 0.4,
      "texture": null
    }
  ],
  "properties": {
    "base_color": {
      "description": "The base color: sRGB [r, g, b], each in [0, 1]",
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
      "const": "edit_appearance"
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
      "description": "The emitted light's color: sRGB [r, g, b], each in [0, 1]",
      "items": {
        "maximum": 1,
        "minimum": 0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "filament_rgba": {
      "description": "Whether a Bambu-family slicer gets the filament's color with the opacity as its alpha (#RRGGBBAA); an imported #RRGGBBAA filament color sets it. Left out: as it is (false for a new one: #RRGGBB)",
      "type": "boolean"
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
  "title": "edit_appearance",
  "type": "object",
  "x-mitcad-restrictions": [
    "id is needed.",
    "MCP refuses a texture (or texture map) read from a file (path without data): give the image as data (base64).",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"}, or inside a text as {\"ref\": \"<a.part>:mount(end_b)\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Appearances

| Command | Fields | Result |
|---|---|---|
| `edit_appearance` | `id`, `name` and any parameters (`"texture": null` removes the texture) | undo step `Edit Appearance Red` unless nothing changes; the library's are refused (copy one with `based_on`) |

## Translucent filament colours

A slicer of the Bambu family keeps a translucent filament's colour with an
alpha, `#RRGGBBAA`. The [import](#import-from-a-slicer) keeps it on the
filament's appearance:

- **Export.** `filament_colour` is the appearance's `display_color`; with
  `filament_rgba` its `opacity` follows as the alpha byte, `FF` and `00`
  too. An unchanged filament is written as it was read. After an edit of
  the appearance the colour and opacity it then has are written, in the
  form it has: `filament_rgba` changes only when a command sets it, so an
  appearance without it stays `#RRGGBB` whatever its opacity. The slots of
  one preset come in with appearances of one name; `edit_appearance`
  changes one of them as long as its name stays.

```json
{"cmd": "edit_appearance", "id": "acme_pla_translucent_colour", "opacity": 0.25}
```

Code: `Appearance::filament_colour` and `filament_alpha`
(`core/model-base/src/appearance.rs`), `print_files::filament_appearance`
and `keeps_alpha`, `FacePrint` (`core/model/src/exchange.rs`). Tests:
`slicer_colour_tests`, `filament_appearance_tests`,
`library_own_colour_tests`, `filament_change_tests`,
`painted_faces_tests`, `merge_one_part_5564_tests`
(`core/model-tests/print`), app.unit `filament_alpha_look`.

## Appearances

- **Classes:** `create_appearance` and `edit_appearance` are file IO when
  a texture reads a file (its base colour image or a map with neither
  `data` nor `"embedded": true`), else the model's own, which MCP runs
  ([Classes of commands and queries](core.md#classes-of-commands-and-queries)).

### Appearances > Texture map sets

is an optional object of the texture, `{"path", "data"}`, a PNG or JPEG
file as the base colour's: `path` relative to the design file's folder or
absolute, `data` (base64, at most 32 MB per image, each map one image)
embeds it. The maps share the base colour's `size`, `rotation` and
`projection`. A map left out of an `edit_appearance` texture is removed
(the texture is replaced as a whole).
