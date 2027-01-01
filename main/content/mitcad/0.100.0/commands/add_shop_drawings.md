{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "add_shop_drawings",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/add_shop_drawings.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/add_shop_drawings.json)

Shop drawings

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/add_shop_drawings.json)

## Native command JSON Schema

Makes shop drawings of the wooden parts in one undo step (Shop Drawings Drawing1): a drawing with a sheet per part, named after it, with a base view looking at its largest face, the views right of it and above it (the dados, grooves and tongues on its edges), the drawing's automatic dimensions, and notes: its size (a Build panel's as cut, from the cut list), material, grain, edge banding and size before banding, and the joints it is in. The parts: the bodies given, else every Build panel and every body a Wood Joint joins (a casework's panels too). Refused in words without parts. Result: drawing, name, sheets \[\{sheet, body, name, views, notes\}\]. model\_reference \{"section": "Shop drawings"\}. Its reference: model\_reference \{"command": "add\_shop\_drawings"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "add_shop_drawings" ` | Yes |  |  |
| ` bodies ` | ` array ` of (` string `) | No | The parts' body uids; left out: every panel and every body a wood joint joins |  |
| ` name ` | ` string ` | No | The drawing's name; default the next free Drawing\<n\> |  |


### Structure: ` bodies `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "add_shop_drawings"
  },
  {
    "bodies": [
      "F2.b0",
      "F5.b0"
    ],
    "cmd": "add_shop_drawings",
    "name": "Bookshelf"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Makes shop drawings of the wooden parts in one undo step (Shop Drawings Drawing1): a drawing with a sheet per part, named after it, with a base view looking at its largest face, the views right of it and above it (the dados, grooves and tongues on its edges), the drawing's automatic dimensions, and notes: its size (a Build panel's as cut, from the cut list), material, grain, edge banding and size before banding, and the joints it is in. The parts: the bodies given, else every Build panel and every body a Wood Joint joins (a casework's panels too). Refused in words without parts. Result: drawing, name, sheets [{sheet, body, name, views, notes}]. model_reference {\"section\": \"Shop drawings\"}. Its reference: model_reference {\"command\": \"add_shop_drawings\"}.",
  "examples": [
    {
      "cmd": "add_shop_drawings"
    },
    {
      "bodies": [
        "F2.b0",
        "F5.b0"
      ],
      "cmd": "add_shop_drawings",
      "name": "Bookshelf"
    }
  ],
  "properties": {
    "bodies": {
      "description": "The parts' body uids; left out: every panel and every body a wood joint joins",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "cmd": {
      "const": "add_shop_drawings"
    },
    "name": {
      "description": "The drawing's name; default the next free Drawing<n>",
      "type": "string"
    }
  },
  "required": [
    "cmd"
  ],
  "title": "add_shop_drawings",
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

Shop drawings

| Command | Fields | Result |
| --- | --- | --- |
| `add_shop_drawings` | `bodies` (body uids; left out: every BUILD panel's bodies, every body a `wood_joint` joins and every body whose material is a wood or a wood-based panel (a Casework's panels too), in that order, each once), `name` (the drawing's; `add_drawing`'s next free `Drawing<n>`) | `drawing`, `name`, `sheets` `[{sheet, body, name, views, notes}]`; undo step `Shop Drawings <name>` |

## Shop drawings

```json
{"cmd": "add_shop_drawings"}
{"cmd": "add_shop_drawings", "bodies": ["F2.b0", "F5.b0"], "name": "Bookshelf"}
```

The drawing (of the root, its automatic dimensions on) has a sheet per
part, named after it (a BUILD panel's component's name, else the body's):
