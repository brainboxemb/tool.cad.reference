{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_render_shot",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_render_shot.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_render_shot.json)

Render settings \> Render shots

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_render_shot.json)

## Native command JSON Schema

Adds a shot of the Render workspace: a named camera an image is rendered through. Result: id. Its reference: model\_reference \{"command": "add\_render\_shot"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_render_shot" ` | Yes |  |  |
| ` display_state ` | ` string \| null ` | No | The display state whose bodies the image shows, by name, without applying it; null or left out: the bodies the design shows |  |
| ` eye ` | ` array ` of (` number `) | No | Where the camera is, mm | minItems: ` 3 `; maxItems: ` 3 ` |
| ` height ` | ` number ` | No | How much of the design the image shows: its height at the target, mm |  |
| ` id ` | ` string ` | No | Its id (the next free shot\<n\> when left out) |  |
| ` name ` | ` string ` | No | Its name, unique among the shots (Shot\<n\> when left out) |  |
| ` perspective ` | ` boolean ` | No | A perspective projection; orthographic when false | default: ` true ` |
| ` target ` | ` array ` of (` number `) | No | The point it looks at, mm | minItems: ` 3 `; maxItems: ` 3 ` |
| ` up ` | ` array ` of (` number `) | No | Upwards in the image, a vector not along the line of sight | minItems: ` 3 `; maxItems: ` 3 ` |


### Structure: ` eye `

- ` Array item ` — ` number `

### Structure: ` target `

- ` Array item ` — ` number `

### Structure: ` up `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_render_shot",
    "eye": [
      300,
      -300,
      200
    ],
    "height": 120,
    "name": "Hero",
    "perspective": true,
    "target": [
      0,
      0,
      0
    ],
    "up": [
      0,
      0,
      1
    ]
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a shot of the Render workspace: a named camera an image is rendered through. Result: id. Its reference: model_reference {\"command\": \"add_render_shot\"}.",
  "examples": [
    {
      "cmd": "add_render_shot",
      "eye": [
        300,
        -300,
        200
      ],
      "height": 120,
      "name": "Hero",
      "perspective": true,
      "target": [
        0,
        0,
        0
      ],
      "up": [
        0,
        0,
        1
      ]
    }
  ],
  "properties": {
    "cmd": {
      "const": "add_render_shot"
    },
    "display_state": {
      "description": "The display state whose bodies the image shows, by name, without applying it; null or left out: the bodies the design shows",
      "type": [
        "string",
        "null"
      ]
    },
    "eye": {
      "description": "Where the camera is, mm",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "height": {
      "description": "How much of the design the image shows: its height at the target, mm",
      "type": "number"
    },
    "id": {
      "description": "Its id (the next free shot<n> when left out)",
      "type": "string"
    },
    "name": {
      "description": "Its name, unique among the shots (Shot<n> when left out)",
      "type": "string"
    },
    "perspective": {
      "default": true,
      "description": "A perspective projection; orthographic when false",
      "type": "boolean"
    },
    "target": {
      "description": "The point it looks at, mm",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "up": {
      "description": "Upwards in the image, a vector not along the line of sight",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "add_render_shot",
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

Render settings > Render shots

| Command | Fields | Result |
|---|---|---|
| `add_render_shot` | the shot's fields, all optional (the workspace's Save Shot sends the view's camera); `id` when not the next free `shot<n>` | `id`; undo step `Add Shot <name>` |
