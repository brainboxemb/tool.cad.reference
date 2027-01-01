{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "symbol.place",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/symbol.place.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/symbol.place.json)

The Symbol Library

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/symbol.place.json)

## Native command JSON Schema

Places a symbol of a library with its base point at a point of a sketch or of a drawing. In a drawing it is a block reference, with a view of a sheet beside it at that view's scale unless the symbol has its size on paper; in a sketch an instance of a sketch block, without the texts, hatches and attributes a sketch block cannot hold (left\_out). One undo step. Result in a drawing: drawing, handle, block, view\_scale, symbol; in a sketch: the sketch edit's with block, instance, left\_out, symbol. Its reference: model\_reference \{"command": "symbol.place"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes |  | minItems: ` 2 `; maxItems: ` 2 ` |
| ` cmd ` | ` "symbol.place" ` | Yes |  |  |
| ` symbol ` | ` string ` | Yes | library:name or library:id (mitcad:Lamp), or a name alone, looked up in This Design, My Library and MitCad in that order |  |
| ` angle ` | ` number ` | No | Radians, counter-clockwise |  |
| ` drawing ` | ` string ` | No | A drawing, by id (D1) or name |  |
| ` sheet ` | ` integer ` | No | A sheet of the drawing (from 0): its paper space; left out, the model space | minimum: ` 0 ` |
| ` sketch ` | ` string ` | No | A 2D sketch's feature id (F1) |  |
| ` values ` | ` object ` | No | Attribute values by tag, in a drawing; those left out take their defaults |  |


### Structure: ` at `

- ` Array item ` — ` number `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      50,
      40
    ],
    "cmd": "symbol.place",
    "drawing": "D1",
    "symbol": "mitcad:Lamp",
    "values": {
      "TAG": "H1"
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Places a symbol of a library with its base point at a point of a sketch or of a drawing. In a drawing it is a block reference, with a view of a sheet beside it at that view's scale unless the symbol has its size on paper; in a sketch an instance of a sketch block, without the texts, hatches and attributes a sketch block cannot hold (left_out). One undo step. Result in a drawing: drawing, handle, block, view_scale, symbol; in a sketch: the sketch edit's with block, instance, left_out, symbol. Its reference: model_reference {\"command\": \"symbol.place\"}.",
  "examples": [
    {
      "at": [
        50,
        40
      ],
      "cmd": "symbol.place",
      "drawing": "D1",
      "symbol": "mitcad:Lamp",
      "values": {
        "TAG": "H1"
      }
    }
  ],
  "properties": {
    "angle": {
      "description": "Radians, counter-clockwise",
      "type": "number"
    },
    "at": {
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "symbol.place"
    },
    "drawing": {
      "description": "A drawing, by id (D1) or name",
      "type": "string"
    },
    "sheet": {
      "description": "A sheet of the drawing (from 0): its paper space; left out, the model space",
      "minimum": 0,
      "type": "integer"
    },
    "sketch": {
      "description": "A 2D sketch's feature id (F1)",
      "type": "string"
    },
    "symbol": {
      "description": "library:name or library:id (mitcad:Lamp), or a name alone, looked up in This Design, My Library and MitCad in that order",
      "type": "string"
    },
    "values": {
      "additionalProperties": {
        "type": "string"
      },
      "description": "Attribute values by tag, in a drawing; those left out take their defaults",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "symbol",
    "at"
  ],
  "title": "symbol.place",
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
| `symbol.place` | `symbol`, `at` ([x, y]), `angle` (radians, default 0), and `sketch`, or `drawing` and `sheet` with `values` (attribute values by tag) | Places it by its base point |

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
