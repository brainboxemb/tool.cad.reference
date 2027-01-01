{
  "referenceBackend": "mitcad",
  "referenceCategory": "commands",
  "referenceKind": "command",
  "referenceVersion": "0.100.0",
  "title": "delete_table",
  "type": "reference",
  "url": "/mitcad/0.100.0/commands/delete_table.html"
}

Commands · headless MCP

[Native JSON](../../../../mitcad/0.100.0/commands/delete_table.json)

Tables

[Schema-only JSON](../../../../mitcad/0.100.0/schemas/delete_table.json)

## Native command JSON Schema

Deletes a table; refused while something uses it (a parameter, a configuration row, a drawing's dimensional constraint). Its reference: model\_reference \{"command": "delete\_table"\}.

Required refers to presence in the current object, not whether the value may be null. Defaults are native schema declarations, not inferred runtime behavior.

| Field | Type | Required here | Description | Constraints |
| --- | --- | --- | --- | --- |
| ` cmd ` | ` "delete_table" ` | Yes |  |  |
| ` name ` | ` string ` | Yes | The table |  |


### Upstream examples (not replay-verified)

```json
[
  {
    "cmd": "delete_table",
    "name": "Screws"
  }
]
```

### Exact Native command JSON Schema

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "additionalProperties": false,
  "description": "Deletes a table; refused while something uses it (a parameter, a configuration row, a drawing's dimensional constraint). Its reference: model_reference {\"command\": \"delete_table\"}.",
  "examples": [
    {
      "cmd": "delete_table",
      "name": "Screws"
    }
  ],
  "properties": {
    "cmd": {
      "const": "delete_table"
    },
    "name": {
      "description": "The table",
      "type": "string"
    }
  },
  "required": [
    "cmd",
    "name"
  ],
  "title": "delete_table",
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
| `delete_table` | `name` | `{}`; refused while something uses it, naming each (`table Made is used by the rule Made sizes`): a parameter (its expression, a limit, or a column as its allowed values), a table pattern, a configuration row, a rule (`in_table`, or a list of its column), an explode view with a step that reads it (`the explode view Explode1`), a CAM setup or operation with a value that does (`the CAM operation Pocket 1 of Setup 1`), or a dimension of a drawing sketch (`table Sizes is used by a sketch dimension of the drawing Drawing1`); undo step `Delete Table <name>` |

## Tables

A design keeps named tables of data (screw sizes, standard dimensions)
that parameter expressions look values up in with `Table.Column` and the
lookup functions `XLOOKUP`, `MATCH` and `INDEX` (the design is
[docs/table-lookups.md](../../../../docs/table-lookups.md); `tables.rs`,
`document/tables.rs`, `api/tables.rs`):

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

### Configurations: options, rows and rules > Configurations and tables

- A column as allowed values makes its parameter a user of the table
  (`used_by` of the `tables` query): a table or column rename rewrites
  the reference, and `delete_table` is refused while an option's values
  or a rule (`in_table`, a list of its column) uses it (`table Made is
  used by the rule Made sizes`).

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

## Optimize Design: unused resources

- The single-item deletes (`delete_appearance`, `delete_material`,
  `delete_print_profile`, `remove_sketch_block`, `remove_property_type`,
  `cam_machine_delete`, `cam_my_post_delete`, `delete_parameter`,
  `delete_table`) keep their own refusals.
