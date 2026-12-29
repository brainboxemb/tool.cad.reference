{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "renumber_inspection_balloons",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/renumber_inspection_balloons.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/renumber_inspection_balloons.json)

Inspection balloons, fiducials and inspection tables

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/renumber_inspection_balloons.json)

## Native command JSON Schema

Renumber Inspection Balloons (mitcad#6963): the drawing's inspection items numbered from 1 without gaps in the order of their numbers; a balloon whose dimension or annotation was deleted is taken away first, with its row and its fiducials. One undo step, none when nothing changes. Result: drawing, renumbered (how many), removed (their ids). Its reference: model\_reference \{"command": "renumber\_inspection\_balloons"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "renumber_inspection_balloons" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "renumber_inspection_balloons",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renumber Inspection Balloons (mitcad#6963): the drawing's inspection items numbered from 1 without gaps in the order of their numbers; a balloon whose dimension or annotation was deleted is taken away first, with its row and its fiducials. One undo step, none when nothing changes. Result: drawing, renumbered (how many), removed (their ids). Its reference: model_reference {\"command\": \"renumber_inspection_balloons\"}.",
  "examples": [
    {
      "cmd": "renumber_inspection_balloons",
      "drawing": "D1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "renumber_inspection_balloons"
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
  "title": "renumber_inspection_balloons",
  "type": "object",
  "x-mitcad-restrictions": [
    "Headless: the document handle is required.",
    "In a model_command array an entry may also name its result with \"as\": \"<name>\", and a later entry may give a value as {\"ref\": \"<name>.<path>\"} (model_reference {\"section\": \"Array\"}); the array resolves both before this schema applies."
  ],
  "x-mitcad-server": "headless"
}
```

Required flags describe the current object only. The exact JSON Schema remains authoritative.

## Native reference text

Inspection balloons, fiducials and inspection tables

| Command | Fields | Result |
|---|---|---|
| `renumber_inspection_balloons` | `drawing` | `drawing`, `renumbered` (how many numbers changed), `removed` (the balloons and fiducials taken away): the balloons whose annotation was deleted go with their fiducials, the others are numbered from 1 without gaps in their order. One undo step; none when nothing changes |

## Inspection balloons, fiducials and inspection tables

```json
{"cmd": "add_inspection_balloons", "drawing": "D1", "annotations": [1, 2, 3, 4]}
{"cmd": "add_inspection_table", "drawing": "D1", "sheet": 1, "at": [30, 280], "own_columns": ["Gauge"]}
{"cmd": "add_fiducial", "drawing": "D1", "sheet": 0, "item": 2, "at": [85, 220], "view": 1}
{"cmd": "renumber_inspection_balloons", "drawing": "D1"}
```

**What is numbered.** A dimension or any other annotation of a view or of
what is drawn on the sheet, a text, a table; not a line, an arc, a hatch or
another inspection item, and none that is hidden or broken. An annotation
has one balloon at most.
