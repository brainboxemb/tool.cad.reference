{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "save_drawing_table_format",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/save_drawing_table_format.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/save_drawing_table_format.json)

Table formats kept in the sheet template

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/save_drawing_table_format.json)

## Native command JSON Schema

Save Format to Template (mitcad#5676): a Bill of Materials', a Hole Table's or a Bend Table's format (every setting but its place, its dock when docked, its letters' height) kept for its kind in its sheet's copy of its template (a sheet with the simple title block takes a copy of the ISO template first). A new table of that kind on the sheet then starts with it; save\_drawing\_template keeps it in the library. One undo step. Result: drawing, sheet, type, format. Its reference: model\_reference \{"command": "save\_drawing\_table\_format"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` annotation ` | ` integer ` | Yes | The table, by its annotation id | minimum: ` 1 ` |
| ` cmd ` | ` "save_drawing_table_format" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "annotation": 3,
    "cmd": "save_drawing_table_format",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Save Format to Template (mitcad#5676): a Bill of Materials', a Hole Table's or a Bend Table's format (every setting but its place, its dock when docked, its letters' height) kept for its kind in its sheet's copy of its template (a sheet with the simple title block takes a copy of the ISO template first). A new table of that kind on the sheet then starts with it; save_drawing_template keeps it in the library. One undo step. Result: drawing, sheet, type, format. Its reference: model_reference {\"command\": \"save_drawing_table_format\"}.",
  "examples": [
    {
      "annotation": 3,
      "cmd": "save_drawing_table_format",
      "drawing": "D1"
    }
  ],
  "properties": {
    "annotation": {
      "description": "The table, by its annotation id",
      "minimum": 1,
      "type": "integer"
    },
    "cmd": {
      "const": "save_drawing_table_format"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "annotation"
  ],
  "title": "save_drawing_table_format",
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

Table formats kept in the sheet template

| Command | Fields | Result |
|---|---|---|
| `save_drawing_table_format` | `drawing`, `annotation` (a Bill of Materials, a Hole Table, a Bend Table, an Inspection Table or a Parameter Table) | `drawing`, `sheet`, `type`, `format`; the table's format kept for its kind in its sheet's copy of its template (a sheet of the simple title block takes a copy of the ISO template first, as `edit_drawing_title_block` does), replacing the kind's format; undo step `Save table format to template of Sheet1 of Drawing1` |

## Table formats kept in the sheet template

```json
{"cmd": "save_drawing_table_format", "drawing": "D1", "annotation": 3}
{"cmd": "apply_drawing_table_format", "drawing": "D1", "annotation": 1}
```

## Inspection balloons and tables

**Its format in the sheet template.** `save_drawing_table_format` and
`apply_drawing_table_format`
([Table formats](#table-formats-kept-in-the-sheet-template)) take an
inspection table; the template keeps the format as `inspection_table`, with
its `own_columns` and `sign_off`.
