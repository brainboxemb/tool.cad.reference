{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_named_view",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_named_view.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_named_view.json)

Named views

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_named_view.json)

## Native command JSON Schema

Saves a camera as a named view. Result: name. Its reference: model\_reference \{"command": "add\_named\_view"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_named_view" ` | Yes |  |  |
| ` eye ` | ` array ` of (` number `) | Yes | Where the camera is, mm | minItems: ` 3 `; maxItems: ` 3 ` |
| ` height ` | ` number ` | Yes | The height the view shows, mm | exclusiveMinimum: ` 0 ` |
| ` target ` | ` array ` of (` number `) | Yes | What it looks at, mm | minItems: ` 3 `; maxItems: ` 3 ` |
| ` up ` | ` array ` of (` number `) | Yes | Its up direction | minItems: ` 3 `; maxItems: ` 3 ` |
| ` display_state ` | ` string ` | No | A Display State by its name that the view brings with its camera; left out: the camera alone |  |
| ` name ` | ` string ` | No | Its name; the next free NamedView\<n\> when left out |  |
| ` orthographic_faces ` | ` boolean ` | No | Perspective with Orthographic Faces: orthographic while the view looks along a face direction | default: ` false ` |
| ` perspective ` | ` boolean ` | No | A perspective view (else orthographic) | default: ` false ` |
| ` replace ` | ` boolean ` | No | Replace a view of the same name instead of refusing | default: ` false ` |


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
    "cmd": "add_named_view",
    "eye": [
      0,
      -200,
      0
    ],
    "height": 120,
    "name": "Front",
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
  "description": "Saves a camera as a named view. Result: name. Its reference: model_reference {\"command\": \"add_named_view\"}.",
  "examples": [
    {
      "cmd": "add_named_view",
      "eye": [
        0,
        -200,
        0
      ],
      "height": 120,
      "name": "Front",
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
      "const": "add_named_view"
    },
    "display_state": {
      "description": "A Display State by its name that the view brings with its camera; left out: the camera alone",
      "type": "string"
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
      "description": "The height the view shows, mm",
      "exclusiveMinimum": 0,
      "type": "number"
    },
    "name": {
      "description": "Its name; the next free NamedView<n> when left out",
      "type": "string"
    },
    "orthographic_faces": {
      "default": false,
      "description": "Perspective with Orthographic Faces: orthographic while the view looks along a face direction",
      "type": "boolean"
    },
    "perspective": {
      "default": false,
      "description": "A perspective view (else orthographic)",
      "type": "boolean"
    },
    "replace": {
      "default": false,
      "description": "Replace a view of the same name instead of refusing",
      "type": "boolean"
    },
    "target": {
      "description": "What it looks at, mm",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    },
    "up": {
      "description": "Its up direction",
      "items": {
        "type": "number"
      },
      "maxItems": 3,
      "minItems": 3,
      "type": "array"
    }
  },
  "required": [
    "cmd",
    "eye",
    "target",
    "up",
    "height"
  ],
  "title": "add_named_view",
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

Named views

| Command | Fields | Result |
|---|---|---|
| `add_named_view` | `name` (the next free `NamedView<n>` when left out), `eye`, `target` (points, mm), `up`, `perspective` (default false), `orthographic_faces` (default false: Perspective with Orthographic Faces, perspective but orthographic while the view looks along one of the six face directions; `perspective` then says what the view was saved in), `height` (mm of the model the view shows at the target), `replace` (default false: a name in use is refused), `display_state` (optional: a [Display State](#display-states) by its name that the view brings with its camera; one that is not there is refused) | `name`; undo step `Add Named View Detail` (`Change Named View Detail` when replaced) unless nothing changes |
