{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "symbol.add",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/symbol.add.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/symbol.add.json)

The Symbol Library

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/symbol.add.json)

## Native command JSON Schema

Export as Symbol: saves 2D geometry of a sketch (sketch and items) or of a drawing (drawing, sheet and handles) in a symbol library, where it is found by its name, group and search words and placed again with symbol.place. What was drawn stays as it is. One undo step for This Design; My Library is outside the design's undo. Result: library, id, version, name, group, words, size, base, replaced, left\_out. Its reference: model\_reference \{"command": "symbol.add"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "symbol.add" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The symbol's name, unique in its library (any case) |  |
| ` base ` | ` array ` of (` number `) | No | The base point, in the selection's coordinates; its middle when left out | minItems: ` 2 `; maxItems: ` 2 ` |
| ` drawing ` | ` string ` | No | A drawing, by id (D1) or name |  |
| ` group ` | ` string ` | No | Its group; / makes a subgroup. Left out, a replaced symbol keeps its own |  |
| ` handles ` | ` array ` of (` string `) | No | The drawing's entities |  |
| ` items ` | ` array ` of (` string `) | No | The sketch's points, curves and texts (p3, c4, t5) |  |
| ` library ` | ` string ` | No | This Design's library (design) or My Library (my) | enum: ` ["design", "my"] ` |
| ` replace ` | ` boolean ` | No | Replaces the library's symbol of that name, refused else; symbols placed before do not change |  |
| ` sheet ` | ` integer ` | No | A sheet of the drawing (from 0): its paper space; left out, the model space | minimum: ` 0 ` |
| ` size ` | ` string ` | No | true (the default, or the replaced symbol's own): drawn at its real size; paper: the same size on paper at every scale | enum: ` ["true", "paper"] ` |
| ` sketch ` | ` string ` | No | A 2D sketch's feature id (F1) |  |
| ` words ` | ` string ` | No | Search words besides the name. Left out, a replaced symbol keeps its own |  |


### Structure: ` base `

- ` Array item ` — ` number `

### Structure: ` handles `

- ` Array item ` — ` string `: An entity's handle, hexadecimal

### Structure: ` items `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "base": [
      0,
      0
    ],
    "cmd": "symbol.add",
    "drawing": "D1",
    "group": "Hydraulic",
    "handles": [
      "2A",
      "2B"
    ],
    "name": "Pump",
    "size": "paper"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Export as Symbol: saves 2D geometry of a sketch (sketch and items) or of a drawing (drawing, sheet and handles) in a symbol library, where it is found by its name, group and search words and placed again with symbol.place. What was drawn stays as it is. One undo step for This Design; My Library is outside the design's undo. Result: library, id, version, name, group, words, size, base, replaced, left_out. Its reference: model_reference {\"command\": \"symbol.add\"}.",
  "examples": [
    {
      "base": [
        0,
        0
      ],
      "cmd": "symbol.add",
      "drawing": "D1",
      "group": "Hydraulic",
      "handles": [
        "2A",
        "2B"
      ],
      "name": "Pump",
      "size": "paper"
    }
  ],
  "properties": {
    "base": {
      "description": "The base point, in the selection's coordinates; its middle when left out",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "symbol.add"
    },
    "drawing": {
      "description": "A drawing, by id (D1) or name",
      "type": "string"
    },
    "group": {
      "description": "Its group; / makes a subgroup. Left out, a replaced symbol keeps its own",
      "type": "string"
    },
    "handles": {
      "description": "The drawing's entities",
      "items": {
        "description": "An entity's handle, hexadecimal",
        "type": "string"
      },
      "type": "array"
    },
    "items": {
      "description": "The sketch's points, curves and texts (p3, c4, t5)",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "library": {
      "description": "This Design's library (design) or My Library (my)",
      "enum": [
        "design",
        "my"
      ],
      "type": "string"
    },
    "name": {
      "description": "The symbol's name, unique in its library (any case)",
      "type": "string"
    },
    "replace": {
      "description": "Replaces the library's symbol of that name, refused else; symbols placed before do not change",
      "type": "boolean"
    },
    "sheet": {
      "description": "A sheet of the drawing (from 0): its paper space; left out, the model space",
      "minimum": 0,
      "type": "integer"
    },
    "size": {
      "description": "true (the default, or the replaced symbol's own): drawn at its real size; paper: the same size on paper at every scale",
      "enum": [
        "true",
        "paper"
      ],
      "type": "string"
    },
    "sketch": {
      "description": "A 2D sketch's feature id (F1)",
      "type": "string"
    },
    "words": {
      "description": "Search words besides the name. Left out, a replaced symbol keeps its own",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "symbol.add",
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

The Symbol Library

| Command | Fields | Does |
|---|---|---|
| `symbol.add` | `name`, `library` (`design`, the default, or `my`), `group` (`/` makes a subgroup), `words`, `size` (`true`, the default, or `paper`), `base` ([x, y] in the selection's coordinates; its middle when left out), `replace` (default false), and `sketch` with `items` (`c4`, `t5`), or `drawing`, `sheet` and `handles` | Export as Symbol: saves the selection; what was drawn stays. A name the library has is refused unless `replace` is true; the replaced symbol keeps its `group`, `words` and `size` where they are left out. One block reference or instance alone gives its block |

## The Symbol Library

```json
{"cmd": "symbol.add", "name": "Pump", "group": "Hydraulic", "size": "paper",
 "drawing": "D1", "handles": ["2A", "2B"], "base": [0, 0]}
{"cmd": "symbol.place", "symbol": "mitcad:Lamp", "drawing": "D1",
 "at": [50, 40], "values": {"TAG": "H1"}}
{"cmd": "symbol.place", "symbol": "Pump", "sketch": "F1", "at": [20, 0]}
{"cmd": "symbol.update", "drawing": "D1", "handle": "2C"}
```

Results: `symbol.add` gives `library`, `id`, `version`, `name`, `group`,
`words`, `size`, `base`, `replaced` and `left_out`; `symbol.place` in a
drawing `drawing`, `handle`, `block`, `view_scale` (the scale of the view
beside it on a sheet, at which a True Size symbol is drawn) and `symbol`, in
a sketch the sketch edit's with `block`, `instance`, `left_out` and
`symbol`; `symbol.update` `updated` (false when it was up to date) and
`symbol`, in a sketch also `lost` (constraints and dimensions on geometry
the new form no longer has) and `left_out`; `symbol.edit` `symbols`;
`symbol.delete` `deleted`; `symbol.copy` and `symbol.import` `added`,
`replaced` and `skipped`; `symbol.export` `exported` and `path`.
