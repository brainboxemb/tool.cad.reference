{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "apply_drawing_table_format",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/apply_drawing_table_format.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/apply_drawing_table_format.json)

Table formats kept in the sheet template

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/apply_drawing_table_format.json)

## Native command JSON Schema

Apply Template Format (mitcad#5676): a table placed before takes its sheet template's format for its kind, every setting and its letters' height, its rows from its own view; it stays where it is unless the format is docked. Refused when the template keeps no format for its kind. One undo step. Result: drawing, annotation. Its reference: model\_reference \{"command": "apply\_drawing\_table\_format"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` annotation ` | ` integer ` | Yes | The table, by its annotation id | minimum: ` 1 ` |
| ` cmd ` | ` "apply_drawing_table_format" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "annotation": 3,
    "cmd": "apply_drawing_table_format",
    "drawing": "D1"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Apply Template Format (mitcad#5676): a table placed before takes its sheet template's format for its kind, every setting and its letters' height, its rows from its own view; it stays where it is unless the format is docked. Refused when the template keeps no format for its kind. One undo step. Result: drawing, annotation. Its reference: model_reference {\"command\": \"apply_drawing_table_format\"}.",
  "examples": [
    {
      "annotation": 3,
      "cmd": "apply_drawing_table_format",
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
      "const": "apply_drawing_table_format"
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
  "title": "apply_drawing_table_format",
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
| `apply_drawing_table_format` | `drawing`, `annotation` | `drawing`, `annotation`; the table takes the template's format for its kind, every setting and its letters' height (a column format the template lacks cleared), its rows from its own view; it keeps its place, its header row put on the other side keeping its grid's lower left corner as Header Row does, and is docked only when the format is; undo step `Apply template format to Bill of Materials 3 of Drawing1`. Refused when the sheet's template keeps no format for its kind ("the sheet's template keeps no format for a Bill of Materials: …") |

## Table formats kept in the sheet template

```json
{"cmd": "save_drawing_table_format", "drawing": "D1", "annotation": 3}
{"cmd": "apply_drawing_table_format", "drawing": "D1", "annotation": 1}
```

- **Unchanged.** Tables already on a sheet keep their settings when its
  template's formats change or another template is chosen, until
  `apply_drawing_table_format`. The built-in ISO, ANSI and Blank
  templates keep no formats.

## Inspection balloons and tables

**Its format in the sheet template.** `save_drawing_table_format` and
`apply_drawing_table_format`
([Table formats](#table-formats-kept-in-the-sheet-template)) take an
inspection table; the template keeps the format as `inspection_table`, with
its `own_columns` and `sign_off`.
