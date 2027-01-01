{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "set_table",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/set_table.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/set_table.json)

Tables

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/set_table.json)

## Native command JSON Schema

Creates or replaces a table that expressions look values up in (Table.Column, XLOOKUP). Result: changed (the parameters whose values changed), moves. Its reference: model\_reference \{"command": "set\_table"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "set_table" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The table's name, by the parameter name rules |  |
| ` table ` | ` object ` | Yes | Its content |  |


### Structure: ` table `

- ` columns ` — ` array ` of (` object `)
    - ` Array item ` — ` object `
        - ` name ` — ` string ` (required in this object)
        - ` unit ` — ` string ` (required in this object): Any unit a parameter takes (mm, in, deg, mm^2), "" for unitless, or Text
- ` comment ` — ` string `: A comment; default: ` "" `
- ` rows ` — ` array ` of (` array ` of (` number \| string \| null `)): A cell per column: a number in the column's unit, a text, or null
    - ` Array item ` — ` array ` of (` number \| string \| null `)
        - ` Array item ` — ` number \| string \| null `

### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "set_table",
    "name": "Screws",
    "table": {
      "columns": [
        {
          "name": "Size",
          "unit": "Text"
        },
        {
          "name": "dk",
          "unit": "mm"
        }
      ],
      "rows": [
        [
          "M5",
          8.5
        ],
        [
          "M6",
          10
        ]
      ]
    }
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Creates or replaces a table that expressions look values up in (Table.Column, XLOOKUP). Result: changed (the parameters whose values changed), moves. Its reference: model_reference {\"command\": \"set_table\"}.",
  "examples": [
    {
      "cmd": "set_table",
      "name": "Screws",
      "table": {
        "columns": [
          {
            "name": "Size",
            "unit": "Text"
          },
          {
            "name": "dk",
            "unit": "mm"
          }
        ],
        "rows": [
          [
            "M5",
            8.5
          ],
          [
            "M6",
            10
          ]
        ]
      }
    }
  ],
  "properties": {
    "cmd": {
      "const": "set_table"
    },
    "name": {
      "description": "The table's name, by the parameter name rules",
      "type": "string"
    },
    "table": {
      "additionalProperties": false,
      "description": "Its content",
      "properties": {
        "columns": {
          "items": {
            "additionalProperties": false,
            "properties": {
              "name": {
                "type": "string"
              },
              "unit": {
                "description": "Any unit a parameter takes (mm, in, deg, mm^2), \"\" for unitless, or Text",
                "type": "string"
              }
            },
            "required": [
              "name",
              "unit"
            ],
            "type": "object"
          },
          "type": "array"
        },
        "comment": {
          "default": "",
          "description": "A comment",
          "type": "string"
        },
        "rows": {
          "description": "A cell per column: a number in the column's unit, a text, or null",
          "items": {
            "items": {
              "type": [
                "number",
                "string",
                "null"
              ]
            },
            "type": "array"
          },
          "type": "array"
        }
      },
      "type": "object"
    }
  },
  "required": [
    "cmd",
    "name",
    "table"
  ],
  "title": "set_table",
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

Tables

| Command | Fields | Result |
|---|---|---|
| `set_table` | `name`, `table`: `comment`, `columns` [{`name`, `unit`}], `rows` (arrays of cells: numbers in the column's unit, texts, null) | `changed`: the parameters whose values changed; `moves`: the configuration options it moved ([Configurations and tables](#configurations-and-tables)); creates the table or replaces it; one undo step `Edit Table <name>`, none for the same table |

## Tables

A design keeps named tables of data (screw sizes, standard dimensions)
that parameter expressions look values up in with `Table.Column` and the
lookup functions `XLOOKUP`, `MATCH` and `INDEX` (the design is
[docs/table-lookups.md](../../../../docs/table-lookups.md); `tables.rs`,
`document/tables.rs`, `api/tables.rs`):

- **Edits re-evaluate.** `set_table` re-evaluates every parameter that
  uses the table, and the parameters that depend on them, in one step.
  When one of them would fail (a key the table does not have, a column of another
  kind) the command is refused with that parameter and its error, and
  nothing changes; a column that a parameter, a table pattern, an explode
  step, a CAM value or a dimension of a drawing sketch uses cannot be left
  out (`column Screws.dk is used by HeadDia`). The features then recompute by
  the usual rule: only those whose parameters changed value, so an edit
  that changes no used value recomputes nothing. What reads the table
  itself, without a parameter between, follows in the same undo step: table
  patterns, Equation Curves of sketches and 3D Equation Curves (their
  formulas and ranges) with the features after them, and the options of a
  linked design (`link_messages` in the answer, as for a parameter edit); an
  edit of another table evaluates none of them. A pattern whose rows or
  parameter steps give copies values of their own is made again when
  those are looked up in the table. An edit that takes an
  option's value out of its column moves the option ([Configurations and
  tables](#configurations-and-tables)).

- **Formulas beside the parameters** count as uses too
  (`document/table_readers.rs`): the expressions of bindings (appearance,
  material, visibility, suppression), of purchased items and of the form,
  the formulas of names, the formulas and ranges of Equation Curves in
  sketches and of 3D Equation Curves, and the options of linked designs
  bound to this design's values. A rename rewrites them in its undo step.
  `delete_table`, and `set_table` without a column they read, are refused
  naming each in words (`table Looks is used by the appearance of Body1`,
  `… by the formula of Wall`, `… by the name of the component Panel Oak`,
  `… by an Equation Curve of Sketch1`, `… by EquationCurve1`, `… by the
  option Length of slide`).

- **Drawings.** The expression of a 2D drafting's dimensional constraint
  can look a value up itself. A rename of the table or the column is
  written into it in the same undo step, a changed cell gives the
  constraint its new size in that step, and `delete_table`, and
  `set_table` without the column, are refused with the drawing (`table
  Sizes is used by a dimensional constraint of the drawing Drawing1`; one
  of another component than the root: `… Drawing1 in Bracket`).

### Tables > Tables as CSV

| Command | Fields | Result |
|---|---|---|
| `import_table_csv` | `name`, `csv` | what it did, as the preview, and `moves`: the configuration options it moved, as `set_table`'s ([Configurations and tables](#configurations-and-tables); empty when the table is already as the file has it); creates the table `name` or replaces it whole (a table it replaces keeps its comment); one undo step `Import Table <name>`, none when the table is already as the file has it |

The preview and the import answer:

| Field | |
|---|---|
| `name` | the table's |
| `created` | the import makes the table (else it replaces the one of its name) |
| `unchanged` | the table is already as the file has it |
| `columns` | in the file's order: `name` (the file's), `renamed` (the table's, when the file's cannot be used; left out otherwise), `unit` (`mm`, `""`, `Text`), `inferred` (the header had no unit) |
| `rows` | the cells as the table keeps them: numbers in their column's unit, texts, null for an empty or refused cell |
| `refused` | cells: `line` (the header is line 1), `column` (the table's name; empty for a cell beyond the last column), `text`, `reason` |
| `changed` | parameters whose values change: `name`, `from`, `to` (`8.5 mm`, a text as it is) |
| `failing` | parameters that would fail: `name`, `error` |
| `summary` | `new table Screws: 5 columns, 3 rows, 1 renamed, 2 inferred, 1 cell refused, 2 parameters change, 1 parameter fails` (the nought counts after the rows left out); `Screws replaced: …`, `Screws unchanged: …` |
| `moves` | the import only: the configuration options it moved (`option`, `from`, `to`, `from_expression`, `to_expression`, `rule`, `text`), as `set_table`'s; the preview does not move anything and has no `moves` |

### Configurations: options, rows and rules > Configurations and tables

- **A table edit** (`set_table`, `import_table_csv`) that takes an
  option's value out of its column moves the option before the parameters
  are evaluated with the new table: to the nearest value for a number (the
  lower of two as near), else to the default row's value when the column
  still has it, else to the column's first value. The cascade then runs as
  after any change, and the command's answer lists every move in `moves`
  (`Size M7 → M6: its possible values Screws.Size`; Rust:
  `Document::configuration_moves`). A driven option is not moved: the
  edit is refused when its value would fail, as for any parameter. The
  edit and the moves are one undo step.

## Drawing sketches

A parameter, a table or a column that a driving value reads is not
deleted: `delete_parameter`, `delete_table` and `set_table` without the
column are refused, naming the drawing (`parameter Reach is used by a
sketch dimension of the drawing Drawing1`; one of another component than
the root: `… Drawing1 in Bracket`). A feature's parameter that one reads
stays as a user parameter when the feature goes, and a sketch's radius
made a diameter leaves the value as it was. Tests:
`core/model-tests/drawing/src/drawing_sketch_users_6734_tests.rs` and
`drawing_parameter_users_6738_tests.rs`.
