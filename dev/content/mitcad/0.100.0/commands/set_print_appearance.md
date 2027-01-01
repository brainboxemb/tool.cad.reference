{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_print_appearance",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_print_appearance.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_print_appearance.json)

Print appearances

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_print_appearance.json)

## Native command JSON Schema

Gives a solid body a print appearance: the height images of its faces' appearances come into the 3D print as relief, outwards from planes and cylinders. It is kept with the body; the body's shape, volume and drawings stay as they are, and only an export with print\_textures writes the relief. The print\_appearance query tells what a setting does on each face first. One undo step. Result: print\_appearance (the setting in force, null without one). Its reference: model\_reference \{"command": "set\_print\_appearance"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_print_appearance" ` | Yes |  |  |
| ` uid ` | ` string ` | Yes | The solid body | pattern: ` "^F(0\|[1-9][0-9]*)\\.b(0\|[1-9][0-9]*)$" ` |
| ` setting ` | ` object \| null ` | No | The print appearance; null or left out takes the body's own away |  |


### Structure: ` setting `

- ` depth ` — ` number ` (required in this object): How far the height image's white stands above its black, mm; 0 takes the relief away; minimum: ` 0 `; maximum: ` 20 `
- ` detail ` — ` number `: The step of the triangles' grid, mm; default: ` 0.4 `; minimum: ` 0.05 `; maximum: ` 10 `
- ` exclude ` — ` array ` of (` string `): Kinds of faces that stay smooth; left out: the first five
    - ` Array item ` — ` string `: enum: ` ["holes", "threads", "machine_elements", "fits_and_joints", "print_bed_face", "fillets_and_chamfers", "emboss"] `
- ` faces ` — ` array ` of (` string `): Faces of the body by their topological names
    - ` Array item ` — ` string `
- ` scope ` — ` string `: all\_but: every face of the body but those in faces, also faces made later; only: those in faces; default: ` "all_but" `; enum: ` ["all_but", "only"] `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_print_appearance",
    "setting": {
      "depth": 0.6
    },
    "uid": "F2.b0"
  },
  {
    "cmd": "set_print_appearance",
    "setting": {
      "depth": 0.4,
      "detail": 0.3,
      "exclude": [
        "holes",
        "threads",
        "emboss"
      ],
      "faces": [
        "F2:end(r{c1})"
      ]
    },
    "uid": "F2.b0"
  },
  {
    "cmd": "set_print_appearance",
    "setting": null,
    "uid": "F2.b0"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Gives a solid body a print appearance: the height images of its faces' appearances come into the 3D print as relief, outwards from planes and cylinders. It is kept with the body; the body's shape, volume and drawings stay as they are, and only an export with print_textures writes the relief. The print_appearance query tells what a setting does on each face first. One undo step. Result: print_appearance (the setting in force, null without one). Its reference: model_reference {\"command\": \"set_print_appearance\"}.",
  "examples": [
    {
      "cmd": "set_print_appearance",
      "setting": {
        "depth": 0.6
      },
      "uid": "F2.b0"
    },
    {
      "cmd": "set_print_appearance",
      "setting": {
        "depth": 0.4,
        "detail": 0.3,
        "exclude": [
          "holes",
          "threads",
          "emboss"
        ],
        "faces": [
          "F2:end(r{c1})"
        ]
      },
      "uid": "F2.b0"
    },
    {
      "cmd": "set_print_appearance",
      "setting": null,
      "uid": "F2.b0"
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_print_appearance"
    },
    "setting": {
      "description": "The print appearance; null or left out takes the body's own away",
      "properties": {
        "depth": {
          "description": "How far the height image's white stands above its black, mm; 0 takes the relief away",
          "maximum": 20,
          "minimum": 0,
          "type": "number"
        },
        "detail": {
          "default": 0.4,
          "description": "The step of the triangles' grid, mm",
          "maximum": 10,
          "minimum": 0.05,
          "type": "number"
        },
        "exclude": {
          "description": "Kinds of faces that stay smooth; left out: the first five",
          "items": {
            "enum": [
              "holes",
              "threads",
              "machine_elements",
              "fits_and_joints",
              "print_bed_face",
              "fillets_and_chamfers",
              "emboss"
            ],
            "type": "string"
          },
          "type": "array"
        },
        "faces": {
          "description": "Faces of the body by their topological names",
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "scope": {
          "default": "all_but",
          "description": "all_but: every face of the body but those in faces, also faces made later; only: those in faces",
          "enum": [
            "all_but",
            "only"
          ],
          "type": "string"
        }
      },
      "required": [
        "depth"
      ],
      "type": [
        "object",
        "null"
      ]
    },
    "uid": {
      "description": "The solid body",
      "pattern": "^F(0|[1-9][0-9]*)\\.b(0|[1-9][0-9]*)$",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "uid"
  ],
  "title": "set_print_appearance",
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

Print appearances

| Command | Fields | Result |
|---|---|---|
| `set_print_appearance` | `uid` (a solid body), `setting` (below; null or left out takes the body's own away) | `print_appearance` as the `bodies` query gives it; one undo step unless nothing changes |

## Print appearances

`setting`:

```json
{"cmd": "set_print_appearance", "uid": "F1.b0", "setting": {"depth": 0.4, "faces": ["F1:top"]}}
{"cmd": "set_print_appearance", "uid": "F1.b0"}
{"query": "print_appearance", "body": "F1.b0", "setting": {"depth": 0.4, "detail": 1}, "mesh": 50000}
{"cmd": "export", "path": "plate.3mf", "bodies": ["F1.b0"], "print_textures": true}
```
