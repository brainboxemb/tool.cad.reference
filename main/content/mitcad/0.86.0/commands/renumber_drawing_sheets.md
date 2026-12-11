{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "renumber_drawing_sheets",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/renumber_drawing_sheets.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/renumber_drawing_sheets.json)

Renumbering a drawing's sheets

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/renumber_drawing_sheets.json)

## Native command JSON Schema

Renames each sheet named Sheet and digits to Sheet and its place in the drawing, from 1; other names stay and their places count. One undo step; none when every default name already matches. Result: drawing, renamed (how many names changed). Its reference: model\_reference \{"command": "renumber\_drawing\_sheets"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "renumber_drawing_sheets" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "renumber_drawing_sheets",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Renames each sheet named Sheet and digits to Sheet and its place in the drawing, from 1; other names stay and their places count. One undo step; none when every default name already matches. Result: drawing, renamed (how many names changed). Its reference: model_reference {\"command\": \"renumber_drawing_sheets\"}.",
  "examples": [
    {
      "cmd": "renumber_drawing_sheets",
      "drawing": "D1"
    }
  ],
  "properties": {
    "cmd": {
      "const": "renumber_drawing_sheets"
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
  "title": "renumber_drawing_sheets",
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

Renumbering a drawing's sheets

| Command | Fields | Result |
| --- | --- | --- |
| `renumber_drawing_sheets` | `drawing` | `drawing`, `renamed` (how many names changed); undo step `Renumber Sheets of Drawing1` |

## Renumbering a drawing's sheets

After a drawing's sheets are moved (`move_drawing_sheet`), their default
names no longer follow their order (`Sheet3`, `Sheet1`, `Sheet2`).
`renumber_drawing_sheets` numbers them again.

```json
{"cmd": "renumber_drawing_sheets", "drawing": "D1"}
```

A default name is `Sheet` followed by digits only (`Sheet3`, `Sheet12`).
Each sheet with one is renamed `Sheet<n>`, `n` its place in the drawing
from 1; a sheet with any other name keeps it, and its place still counts
(`Sheet4`, `Assembly`, `Sheet1` become `Sheet1`, `Assembly`, `Sheet3`).
Only names change: the order, the views, annotations, notes, templates
and title blocks stay, and the title blocks' sheet numbers, which follow
the places, are the same. One undo step; when every default name already
matches, `renamed` is 0 and there is no change and no undo step. A
drawing that is not there is refused.
