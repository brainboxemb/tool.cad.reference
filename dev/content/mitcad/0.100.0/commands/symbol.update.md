{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "symbol.update",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/symbol.update.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/symbol.update.json)

The Symbol Library

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/symbol.update.json)

## Native command JSON Schema

Update from Library: brings a placed symbol up to the form its library has now, for every reference of its block in the drawing, or every instance in the design's sketches. Placed symbols never change without it. One undo step. Result: updated (false when it was up to date), symbol; in a sketch also lost (constraints and dimensions on geometry that is gone) and left\_out. Its reference: model\_reference \{"command": "symbol.update"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "symbol.update" ` | Yes |  |  |
| ` drawing ` | ` string ` | No | A drawing, by id (D1) or name |  |
| ` handle ` | ` string ` | No | An entity's handle, hexadecimal |  |
| ` instance ` | ` string ` | No | The sketch's block instance (k3) |  |
| ` sheet ` | ` integer ` | No | A sheet of the drawing (from 0): its paper space; left out, the model space | minimum: ` 0 ` |
| ` sketch ` | ` string ` | No | A 2D sketch's feature id (F1) |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "symbol.update",
    "drawing": "D1",
    "handle": "2C"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Update from Library: brings a placed symbol up to the form its library has now, for every reference of its block in the drawing, or every instance in the design's sketches. Placed symbols never change without it. One undo step. Result: updated (false when it was up to date), symbol; in a sketch also lost (constraints and dimensions on geometry that is gone) and left_out. Its reference: model_reference {\"command\": \"symbol.update\"}.",
  "examples": [
    {
      "cmd": "symbol.update",
      "drawing": "D1",
      "handle": "2C"
    }
  ],
  "properties": {
    "cmd": {
      "const": "symbol.update"
    },
    "drawing": {
      "description": "A drawing, by id (D1) or name",
      "type": "string"
    },
    "handle": {
      "description": "An entity's handle, hexadecimal",
      "type": "string"
    },
    "instance": {
      "description": "The sketch's block instance (k3)",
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
    }
  },
  "required": [
    "cmd"
  ],
  "title": "symbol.update",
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
| `symbol.update` | `sketch` and `instance`, or `drawing`, `sheet` and `handle` | Update from Library: every reference of the block in the drawing, or every instance in the design's sketches |

## The Symbol Library

**Placed symbols never change by themselves.** A library's symbol replaced,
renamed or deleted leaves every drawing and sketch as it is; `symbol.update`
brings the placed ones up to the library's present form on request.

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
