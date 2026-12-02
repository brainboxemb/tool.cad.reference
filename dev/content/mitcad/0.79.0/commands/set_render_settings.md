{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.79.0",
  "title": "set_render_settings",
  "type": "reference",
  "url": "/mitcad/0.79.0/commands/set_render_settings.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.79.0/commands/set_render_settings.json)

Commands \> Render settings

[Schema-only JSON](../../../../mitcad/0.79.0/schemas/set_render_settings.json)

## Native command JSON Schema

Changes the given fields of the render settings, per section. Result: changed. Its reference: model\_reference \{"command": "set\_render\_settings"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_render_settings" ` | Yes |  |  |
| ` background ` | ` object ` | No | What the render shows behind the bodies; the fields given change, null gives a field its default |  |
| ` environment ` | ` object ` | No | The light around the design; the fields given change, null gives a field its default |  |
| ` film ` | ` object ` | No | The exposure; the fields given change, null gives a field its default |  |
| ` ground ` | ` object ` | No | The ground under the design; the fields given change, null gives a field its default |  |
| ` output ` | ` object ` | No | The image; the fields given change, null gives a field its default |  |


### Structure: ` background `

- ` color ` — ` array ` of (` number `): color: the colour: sRGB \[r, g, b\], each in \[0, 1\]; minItems: ` 3 `; maxItems: ` 3 `
    - ` Array item ` — ` number `: minimum: ` 0 `; maximum: ` 1 `
- ` mode ` — ` string `: The view's background, a colour, or the environment; enum: ` ["view", "color", "environment"] `

### Structure: ` environment `

- ` image ` — ` string \| null `: image: the HDR image file
- ` preset ` — ` string `: The lighting; enum: ` ["studio", "studio_white", "studio_dark", "outdoor", "image"] `
- ` rotation ` — ` number `: Its rotation about Z, radians
- ` strength ` — ` number `: Its strength (at most 100)
- ` sun_azimuth ` — ` number `: outdoor: the sun's azimuth, radians
- ` sun_elevation ` — ` number `: outdoor: the sun's elevation, radians

### Structure: ` film `

- ` exposure ` — ` number `: Exposure in stops (-10 to 10)
- ` view_transform ` — ` string `: How light becomes colours; enum: ` ["standard", "filmic", "neutral"] `

### Structure: ` ground `

- ` height ` — ` number \| null `: The ground's height, mm (null: under the design)
- ` reflections ` — ` boolean `: Reflections on the ground
- ` shadows ` — ` boolean `: Shadows on the ground

### Structure: ` output `

- ` aspect ` — ` string `: The view's aspect or width x height; enum: ` ["view", "fixed"] `
- ` denoise ` — ` boolean `: Denoise
- ` format ` — ` string `: The file's format; enum: ` ["png", "png16", "jpeg", "exr"] `
- ` height ` — ` integer `: fixed: height in pixels
- ` quality ` — ` integer `: jpeg: its quality
- ` samples ` — ` integer `: Samples per pixel
- ` time_limit ` — ` number `: A time limit in seconds
- ` transparent ` — ` boolean `: A transparent background
- ` width ` — ` integer `: Width in pixels

### Upstream examples (not replay-verified)

```json
[
  {
    "background": {
      "color": [
        1,
        1,
        1
      ],
      "mode": "color"
    },
    "cmd": "set_render_settings",
    "film": {
      "exposure": 0.5,
      "view_transform": "filmic"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Changes the given fields of the render settings, per section. Result: changed. Its reference: model_reference {\"command\": \"set_render_settings\"}.",
  "examples": [
    {
      "background": {
        "color": [
          1,
          1,
          1
        ],
        "mode": "color"
      },
      "cmd": "set_render_settings",
      "film": {
        "exposure": 0.5,
        "view_transform": "filmic"
      }
    }
  ],
  "properties": {
    "background": {
      "additionalProperties": false,
      "description": "What the render shows behind the bodies; the fields given change, null gives a field its default",
      "properties": {
        "color": {
          "description": "color: the colour: sRGB [r, g, b], each in [0, 1]",
          "items": {
            "maximum": 1,
            "minimum": 0,
            "type": "number"
          },
          "maxItems": 3,
          "minItems": 3,
          "type": "array"
        },
        "mode": {
          "description": "The view's background, a colour, or the environment",
          "enum": [
            "view",
            "color",
            "environment"
          ],
          "type": "string"
        }
      },
      "type": "object"
    },
    "cmd": {
      "const": "set_render_settings"
    },
    "environment": {
      "additionalProperties": false,
      "description": "The light around the design; the fields given change, null gives a field its default",
      "properties": {
        "image": {
          "description": "image: the HDR image file",
          "type": [
            "string",
            "null"
          ]
        },
        "preset": {
          "description": "The lighting",
          "enum": [
            "studio",
            "studio_white",
            "studio_dark",
            "outdoor",
            "image"
          ],
          "type": "string"
        },
        "rotation": {
          "description": "Its rotation about Z, radians",
          "type": "number"
        },
        "strength": {
          "description": "Its strength (at most 100)",
          "type": "number"
        },
        "sun_azimuth": {
          "description": "outdoor: the sun's azimuth, radians",
          "type": "number"
        },
        "sun_elevation": {
          "description": "outdoor: the sun's elevation, radians",
          "type": "number"
        }
      },
      "type": "object"
    },
    "film": {
      "additionalProperties": false,
      "description": "The exposure; the fields given change, null gives a field its default",
      "properties": {
        "exposure": {
          "description": "Exposure in stops (-10 to 10)",
          "type": "number"
        },
        "view_transform": {
          "description": "How light becomes colours",
          "enum": [
            "standard",
            "filmic",
            "neutral"
          ],
          "type": "string"
        }
      },
      "type": "object"
    },
    "ground": {
      "additionalProperties": false,
      "description": "The ground under the design; the fields given change, null gives a field its default",
      "properties": {
        "height": {
          "description": "The ground's height, mm (null: under the design)",
          "type": [
            "number",
            "null"
          ]
        },
        "reflections": {
          "description": "Reflections on the ground",
          "type": "boolean"
        },
        "shadows": {
          "description": "Shadows on the ground",
          "type": "boolean"
        }
      },
      "type": "object"
    },
    "output": {
      "additionalProperties": false,
      "description": "The image; the fields given change, null gives a field its default",
      "properties": {
        "aspect": {
          "description": "The view's aspect or width x height",
          "enum": [
            "view",
            "fixed"
          ],
          "type": "string"
        },
        "denoise": {
          "description": "Denoise",
          "type": "boolean"
        },
        "format": {
          "description": "The file's format",
          "enum": [
            "png",
            "png16",
            "jpeg",
            "exr"
          ],
          "type": "string"
        },
        "height": {
          "description": "fixed: height in pixels",
          "type": "integer"
        },
        "quality": {
          "description": "jpeg: its quality",
          "type": "integer"
        },
        "samples": {
          "description": "Samples per pixel",
          "type": "integer"
        },
        "time_limit": {
          "description": "A time limit in seconds",
          "type": "number"
        },
        "transparent": {
          "description": "A transparent background",
          "type": "boolean"
        },
        "width": {
          "description": "Width in pixels",
          "type": "integer"
        }
      },
      "type": "object"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "set_render_settings",
  "type": "object",
  "x-mitcad-restrictions": [
    "MCP refuses environment.image (an image file read).",
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Commands > Render settings

| Command | Fields | Result |
|---|---|---|
| `set_render_settings` | per section (`environment`, `background`, `ground`, `film`, `output`) an object of the fields that change; `null` gives a field its default (none for `image` and `height`) | `changed`; undo step `Change Render Settings` unless nothing changes |

### Commands > Render lights

- At most 64 lights; ids are unique. Values out of range, unknown fields
  or kinds and unknown ids are refused with the light's place
  (``lights.light1.power must be between 0 and 1000000, got -1``);
  nothing changes then. `set_render_settings` has no `lights`;
  `reset_render_settings` removes them with the other settings.

### Commands > Render output

The final render to an image file (mitcad#48; File > Render Image and
`mitcad-cli render`, `docs/rendering.md` "Final render"): the render
settings' fifth section, `output`, with the same rules as the others
(`set_render_settings` with `"output": {...}`, null for a field's
default; saved when not the defaults, so files of mitcad#47 open with
them; compared field by field, `render.output.format png -> exr`).

### Commands > Render shots

- At most 256 shots; ids and names are unique. Values out of range,
  unknown fields, a camera that looks nowhere and unknown ids are refused
  with the shot's place (``shots.shot1: up must not be along the line of
  sight``); nothing changes then. `set_render_settings` has no `shots`,
  and `reset_render_settings` keeps them: they are cameras, not settings.
