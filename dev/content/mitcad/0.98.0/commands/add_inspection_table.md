{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.98.0",
  "title": "add_inspection_table",
  "type": "reference",
  "url": "/mitcad/0.98.0/commands/add_inspection_table.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.98.0/commands/add_inspection_table.json)

Inspection balloons, fiducials and inspection tables

[Schema-only JSON](../../../../mitcad/0.98.0/schemas/add_inspection_table.json)

## Native command JSON Schema

Inspection Table (mitcad#6963): one row per inspection balloon of the drawing, on whatever sheet: its item, name, dimension, tolerance, fiducials, and blank cells to fill in by hand (fields of the exported PDF's form), with a final sign-off row. Starts with the format its sheet's template keeps. One undo step. Result: drawing, annotation. Its reference: model\_reference \{"command": "add\_inspection\_table"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` at ` | ` array ` of (` number `) | Yes | Its upper left corner: \[x, y\] in sheet mm | minItems: ` 2 `; maxItems: ` 2 ` |
| ` cmd ` | ` "add_inspection_table" ` | Yes |  |  |
| ` drawing ` | ` string ` | Yes | The drawing: its id (D1) or name |  |
| ` own_columns ` | ` array ` of (` string `) | No | The names of its own columns |  |
| ` sheet ` | ` integer ` | No | The sheet by its index | default: ` 0 `; minimum: ` 0 ` |
| ` sign_off ` | ` boolean ` | No | The final sign-off row: Serial Number, Purchase Order, Company Name, Signatory, Date-Time, Signature | default: ` true ` |
| ` table ` | ` object ` | No | Its settings: columns (item, name, dimension, tolerance, fiducial, inspected\_value, inspection\_date, inspector, own:\<name\>), sort, descending, title, column\_formats, row\_height, header\_row, header\_style, split\_rows, dock (model\_reference \{"section": "Inspection balloons, fiducials and inspection tables"\}) |  |


### Structure: ` at `

- ` Array item ` — ` number `

### Structure: ` own_columns `

- ` Array item ` — ` string `

### Upstream examples (not replay-verified)

```json
[
  {
    "at": [
      20,
      280
    ],
    "cmd": "add_inspection_table",
    "drawing": "D1",
    "own_columns": [
      "Gauge"
    ],
    "sheet": 1
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Inspection Table (mitcad#6963): one row per inspection balloon of the drawing, on whatever sheet: its item, name, dimension, tolerance, fiducials, and blank cells to fill in by hand (fields of the exported PDF's form), with a final sign-off row. Starts with the format its sheet's template keeps. One undo step. Result: drawing, annotation. Its reference: model_reference {\"command\": \"add_inspection_table\"}.",
  "examples": [
    {
      "at": [
        20,
        280
      ],
      "cmd": "add_inspection_table",
      "drawing": "D1",
      "own_columns": [
        "Gauge"
      ],
      "sheet": 1
    }
  ],
  "properties": {
    "at": {
      "description": "Its upper left corner: [x, y] in sheet mm",
      "items": {
        "type": "number"
      },
      "maxItems": 2,
      "minItems": 2,
      "type": "array"
    },
    "cmd": {
      "const": "add_inspection_table"
    },
    "drawing": {
      "description": "The drawing: its id (D1) or name",
      "type": "string"
    },
    "own_columns": {
      "description": "The names of its own columns",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "sheet": {
      "default": 0,
      "description": "The sheet by its index",
      "minimum": 0,
      "type": "integer"
    },
    "sign_off": {
      "default": true,
      "description": "The final sign-off row: Serial Number, Purchase Order, Company Name, Signatory, Date-Time, Signature",
      "type": "boolean"
    },
    "table": {
      "description": "Its settings: columns (item, name, dimension, tolerance, fiducial, inspected_value, inspection_date, inspector, own:<name>), sort, descending, title, column_formats, row_height, header_row, header_style, split_rows, dock (model_reference {\"section\": \"Inspection balloons, fiducials and inspection tables\"})",
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "drawing",
    "at"
  ],
  "title": "add_inspection_table",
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
| `add_inspection_table` | `drawing`, `sheet` (0), `at` (its upper left corner), `table` (settings, as [every table's](#tables-on-drawing-views)), `own_columns`, `sign_off` (true) | `drawing`, `annotation`; it starts with the format its sheet's template keeps for inspection tables |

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
