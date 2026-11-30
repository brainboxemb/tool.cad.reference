{
  "referenceBackend": "mitcad",
  "referenceCategory": "queries",
  "referenceKind": "command",
  "referenceVersion": "0.77.0",
  "title": "tables",
  "type": "reference",
  "url": "/mitcad/0.77.0/queries/tables.html"
}

Queries · headless MCP

[Native JSON](../../../../mitcad/0.77.0/queries/tables.json)

Tables

## Native reference text

Tables

| | Fields | Result |
|---|---|---|
| query `tables` | `name` (optional: only that table) | `tables`: each with `name`, `comment`, `columns`, `rows`, `used_by` (the parameters that use it), `problems` (first cells more than one row has: lookups find the first) |

## Configurations and tables

- A column as allowed values makes its parameter a user of the table
  (`used_by` of the `tables` query): a table or column rename rewrites
  the reference, and deleting the table is refused while an option's
  values or a rule (`in_table`, a list of its column) uses it (`table
  Made is used by the rule Made sizes`).

## Tables

The other queries:

- `formula_help`: `tables`, each table's `name` and `columns` (`name`,
  `unit`), for completion.

- `diff`: a `tables` section (the "Tables" lines of the text), by name:
  tables added, deleted, renamed (the same content under another name),
  and changed ones by their comment, columns (`column Pitch added`,
  `column dk mm -> in`) and rows (`table Screws row 3 (M5): dk 8.5 mm ->
  8.7 mm`); rows are matched by their first cell when it tells them apart.
