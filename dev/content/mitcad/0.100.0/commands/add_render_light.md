{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_render_light",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_render_light.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_render_light.json)

Render settings \> Render lights

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_render_light.json)

## Native command JSON Schema

Adds a light of the render settings with the fields given (all optional). Result: id. Its reference: model\_reference \{"command": "add\_render\_light"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_render_light" ` | Yes |  |  |
| ` angle ` | ` number ` | No | Sun: the angular diameter of the sun's disc, radians (0: sharp shadows) |  |
| ` color ` | ` array ` of (` number `) | No | Its color: sRGB \[r, g, b\], each in \[0, 1\] | minItems: ` 3 `; maxItems: ` 3 ` |
| ` direction ` | ` array ` of (` number `) | No | Where it shines (spot, area, sun), a vector | minItems: ` 3 `; maxItems: ` 3 ` |
| ` enabled ` | ` boolean ` | No | Off: kept but not lighting | default: ` true ` |
| ` id ` | ` string ` | No | Its id (the next free light\<n\> when left out) |  |
| ` name ` | ` string ` | No | Its name (Light\<n\> when left out) |  |
| ` position ` | ` array ` of (` number `) | No | Where the light is, mm (not for sun) | minItems: ` 3 `; maxItems: ` 3 ` |
| ` power ` | ` number ` | No | Point, spot, area: watts; sun: W/m² where it falls straight |  |
| ` shape ` | ` string ` | No | Area: a rectangle or a disc | enum: ` ["rectangle", "disc"] ` |
| ` size ` | ` number ` | No | Point, spot: the ball's diameter (0: hard shadows); area: the rectangle's width or the disc's diameter, mm |  |
| ` size_y ` | ` number ` | No | Area: the rectangle's height, mm |  |
| ` space ` | ` string ` | No | Where position and direction are given: in the design (world, the default) or relative to the camera, following the view | enum: ` ["world", "camera"] ` |
| ` spot_angle ` | ` number ` | No | Spot: the cone's full angle, radians |  |
| ` spot_blend ` | ` number ` | No | Spot: how softly the cone's edge fades, 0 (sharp) to 1 | minimum: ` 0 `; maximum: ` 1 ` |
| ` type ` | ` string ` | No | Its kind (point, the default): sets the default power | enum: ` ["point", "spot", "area", "sun"] ` |


### Structure: ` color `

- ` Array item ` — ` number `: minimum: ` 0 `; maximum: ` 1 `

### Structure: ` direction `

- ` Array item ` — ` number `

### Structure: ` position `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_render_light",
    "direction": [
      0,
      0,
      -1
    ],
    "position": [
      0,
      0,
      300
    ],
    "power": 10,
    "type": "spot"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a light of the render settings with the fields given (all optional). Result: id. Its reference: model_reference {\"command\": \"add_render_light\"}.",
  "examples": [
    {
      "cmd": "add_render_light",
      "direction": [
        0,
        0,
        -1
      ],
      "position": [
        0,
        0,
        300
      ],
      "power": 10,
      "type": "spot"
    }
  ],
  "properties": {
    "angle": {
      "description": "Sun: the angular diameter of the sun's disc, radians (0: sharp shadows)",
      "type": "number"
    },
    "cmd": {
      "const": "add_render_light"
    },
    "color": {
      "description": "Its color: sRGB [r, g, b], each in [0, 1]",
      "items": {
        "maximum": 1,
        "minimum": 0,
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "direction": {
      "description": "Where it shines (spot, area, sun), a vector",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "enabled": {
      "default": true,
      "description": "Off: kept but not lighting",
      "type": "boolean"
    },
    "id": {
      "description": "Its id (the next free light<n> when left out)",
      "type": "string"
    },
    "name": {
      "description": "Its name (Light<n> when left out)",
      "type": "string"
    },
    "position": {
      "description": "Where the light is, mm (not for sun)",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "power": {
      "description": "Point, spot, area: watts; sun: W/m² where it falls straight",
      "type": "number"
    },
    "shape": {
      "description": "Area: a rectangle or a disc",
      "enum": [
        "rectangle",
        "disc"
      ],
      "type": "string"
    },
    "size": {
      "description": "Point, spot: the ball's diameter (0: hard shadows); area: the rectangle's width or the disc's diameter, mm",
      "type": "number"
    },
    "size_y": {
      "description": "Area: the rectangle's height, mm",
      "type": "number"
    },
    "space": {
      "description": "Where position and direction are given: in the design (world, the default) or relative to the camera, following the view",
      "enum": [
        "world",
        "camera"
      ],
      "type": "string"
    },
    "spot_angle": {
      "description": "Spot: the cone's full angle, radians",
      "type": "number"
    },
    "spot_blend": {
      "description": "Spot: how softly the cone's edge fades, 0 (sharp) to 1",
      "maximum": 1,
      "minimum": 0,
      "type": "number"
    },
    "type": {
      "description": "Its kind (point, the default): sets the default power",
      "enum": [
        "point",
        "spot",
        "area",
        "sun"
      ],
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "add_render_light",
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

Render settings > Render lights

| Command | Fields | Result |
|---|---|---|
| `add_render_light` | the light's fields (`type` sets the default `power`), all optional; `id` when not the next free `light<n>` | `id`; undo step `Add Light <name>` |
