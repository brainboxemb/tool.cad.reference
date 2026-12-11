{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.86.0",
  "title": "duplicate_drawing_sheet",
  "type": "reference",
  "url": "/mitcad/0.86.0/commands/duplicate_drawing_sheet.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.86.0/commands/duplicate_drawing_sheet.json)

Duplicating drawing sheets and copying sheet items

[Schema-only JSON](../../../../mitcad/0.86.0/schemas/duplicate_drawing_sheet.json)

## Native command JSON Schema

Adds a copy of a sheet right after it: its setup and copies of its views, annotations, text notes and lines at the same places, each with a fresh id; a copied section's, detail's or datum label's letter is the next free one. Named the next free Sheet\<n\>, or \<name\> Copy for a sheet with a name of its own. Not on a cut sheet. One undo step. Result: drawing, sheet (the copy's place), name. Its reference: model\_reference \{"command": "duplicate\_drawing\_sheet"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "duplicate_drawing_sheet" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` sheet ` | ` integer ` | Yes | The sheet duplicated, from 0 | minimum: ` 0 ` |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "duplicate_drawing_sheet",
    "drawing": "D1",
    "sheet": 0
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Adds a copy of a sheet right after it: its setup and copies of its views, annotations, text notes and lines at the same places, each with a fresh id; a copied section's, detail's or datum label's letter is the next free one. Named the next free Sheet<n>, or <name> Copy for a sheet with a name of its own. Not on a cut sheet. One undo step. Result: drawing, sheet (the copy's place), name. Its reference: model_reference {\"command\": \"duplicate_drawing_sheet\"}.",
  "examples": [
    {
      "cmd": "duplicate_drawing_sheet",
      "drawing": "D1",
      "sheet": 0
    }
  ],
  "properties": {
    "cmd": {
      "const": "duplicate_drawing_sheet"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "sheet": {
      "description": "The sheet duplicated, from 0",
      "minimum": 0,
      "type": "integer"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "sheet"
  ],
  "title": "duplicate_drawing_sheet",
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

Duplicating drawing sheets and copying sheet items

| Command or query | Fields | Result |
| --- | --- | --- |
| `duplicate_drawing_sheet` | `drawing`, `sheet` | `drawing`, `sheet` (the copy's place), `name`; undo step `Duplicate Sheet1 of Drawing1` |

## Duplicating drawing sheets and copying sheet items

```json
{"cmd": "duplicate_drawing_sheet", "drawing": "D1", "sheet": 0}
{"query": "copy_drawing_items", "drawing": "D1", "sheet": 0, "views": [1, 2], "annotations": [7]}
{"cmd": "paste_drawing_items", "drawing": "D1", "sheet": 1, "items": {"notes": [{"id": 7, "text": "NOTE", "at": [60, 60]}], "anchor": [60, 60]}, "at": [200, 150]}
```

`duplicate_drawing_sheet` inserts the copy right after the sheet, with
its size, orientation, projection, units, template, title block,
automatic annotations and hatching, and copies of its views, annotations,
text notes and lines at the same places. A sheet named `Sheet` and digits
gives the copy the first free `Sheet<n>`; another name gives
`<name> Copy` (`<name> Copy 2`, … when taken).
