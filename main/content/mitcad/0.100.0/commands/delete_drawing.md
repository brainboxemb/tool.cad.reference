{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_drawing",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_drawing.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_drawing.json)

Drawings in the design

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_drawing.json)

## Native command JSON Schema

Deletes a drawing (or a cut sheet). Result: drawing. Its reference: model\_reference \{"command": "delete\_drawing"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_drawing" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_drawing",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a drawing (or a cut sheet). Result: drawing. Its reference: model_reference {\"command\": \"delete_drawing\"}.",
  "examples": [
    {
      "cmd": "delete_drawing",
      "drawing": "D1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_drawing"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing"
  ],
  "title": "delete_drawing",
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

Drawings in the design

| Command | Fields | Result |
|---|---|---|
| `delete_drawing` | `drawing` (a drawing or a cut sheet) | `drawing`; undo step `Delete Drawing1` |

## Drawings in the design

On a cut sheet ([Cut sheets](manufacturing.md#cut-sheets)) the generic
commands work on its parts as on views: `edit_drawing_view` with `place`,
`move` or `rotation` (any other field is refused), `delete_drawing_view`,
`edit_drawing` (its name) and `delete_drawing`; `add_drawing_view` is
refused. `export_drawing` with the cut sheet as `drawing` writes it as
`export_cut_sheet` does, without labels.

### Cut sheets > Cut sheet parts

The generic drawing commands work on a cut sheet's parts as on views:
`edit_drawing_view` with `place`, `move` or `rotation` (any other field
is refused), `delete_drawing_view`, `edit_drawing` (its name),
`delete_drawing`; `add_drawing_view` is refused. `export_drawing` with
the cut sheet as `drawing` writes it as `export_cut_sheet` does, without
labels.
